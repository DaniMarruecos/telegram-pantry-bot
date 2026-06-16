"""Punto de entrada del bot: polling de Telegram.

Carga configuración de .env, inicializa la BD, arranca el scheduler
de alertas y pone el bot a escuchar mensajes.

Variables de entorno requeridas (.env):
  TELEGRAM_TOKEN  — token del bot (BotFather)
  CHAT_ID         — ID del grupo autorizado
  OPENAI_API_KEY  — clave de OpenAI
"""

from __future__ import annotations

import http.server
import logging
import os
import socketserver
import threading

from dotenv import load_dotenv
from telegram import Update
from telegram.ext import Application, MessageHandler, filters

from src import db, dispatcher, llm
from src.scheduler import arrancar_scheduler

logger = logging.getLogger(__name__)


def _filtro_mensajes(chat_id: int):
    """Texto (no comandos) del chat autorizado. Filtro de primera capa;
    `_handle_message` repite el chequeo como defensa en profundidad."""
    return filters.TEXT & ~filters.COMMAND & filters.Chat(chat_id=chat_id)


def _configurar_logging() -> None:
    """Configura logging global y silencia `httpx` a WARNING.

    `httpx` (cliente HTTP usado por python-telegram-bot) loguea a nivel INFO la
    URL completa de cada request a la API de Telegram, que incluye el
    `TELEGRAM_TOKEN` en la ruta (`https://api.telegram.org/bot<TOKEN>/...`). Sin
    este silenciado el token queda expuesto en los logs de la aplicación
    independientemente de `LOG_LEVEL`.
    """
    nivel = getattr(logging, os.getenv("LOG_LEVEL", "INFO").upper(), logging.INFO)
    logging.basicConfig(
        format="%(asctime)s %(levelname)s %(name)s: %(message)s",
        level=nivel,
    )
    logging.getLogger("httpx").setLevel(logging.WARNING)


def _ruta_db() -> str:
    """Ruta del fichero SQLite. Configurable vía `DB_PATH` para apuntar a un
    volumen persistente en producción (el panel de la plataforma da el punto de
    montaje); por defecto `casita.db` en el directorio de trabajo."""
    return os.getenv("DB_PATH", "casita.db")


def _puerto_salud() -> int:
    """Puerto para el servidor de salud. 0 = desactivado (sin PORT en env)."""
    try:
        return int(os.getenv("PORT", "0"))
    except (ValueError, TypeError):
        return 0


def _arrancar_servidor_salud(puerto: int) -> None:
    """Mini servidor HTTP en hilo daemon: responde 200 a cualquier GET.
    La plataforma pinguea este puerto para mantener la app activa."""
    class _Handler(http.server.BaseHTTPRequestHandler):
        def do_GET(self):
            self.send_response(200)
            self.end_headers()
            self.wfile.write(b"ok")

        def log_message(self, fmt, *args):
            pass  # silencia el log de acceso de http.server

    class _ReuseServer(socketserver.TCPServer):
        allow_reuse_address = True

    servidor = _ReuseServer(("", puerto), _Handler)
    hilo = threading.Thread(target=servidor.serve_forever, daemon=True)
    hilo.start()
    logger.info("Servidor de salud arrancado en puerto %d", puerto)


async def _handle_message(update: Update, context) -> None:
    """Handler único: texto → dispatcher → respuesta al chat."""
    # Defensa en profundidad: filters.Chat ya filtra en capa de Application.
    chat_id_autorizado = context.bot_data["chat_id"]
    if update.effective_chat.id != chat_id_autorizado:
        return

    texto = update.message.text or ""
    user_id = update.effective_user.id
    conn = context.bot_data["conn"]
    cliente_llm = context.bot_data["cliente_llm"]

    respuesta = dispatcher.procesar_mensaje(texto, user_id, conn, cliente_llm)
    await update.message.reply_text(respuesta)


def main() -> None:
    load_dotenv()

    token = os.environ["TELEGRAM_TOKEN"]
    chat_id = int(os.environ["CHAT_ID"])

    _configurar_logging()

    conn = db.conectar(_ruta_db())
    db.init_db(conn)
    cliente_llm_inst = llm.crear_cliente()

    app = Application.builder().token(token).build()
    app.bot_data.update(
        {
            "conn": conn,
            "cliente_llm": cliente_llm_inst,
            "chat_id": chat_id,
        }
    )

    app.add_handler(MessageHandler(_filtro_mensajes(chat_id), _handle_message))

    arrancar_scheduler(app, conn)
    puerto = _puerto_salud()
    if puerto:
        _arrancar_servidor_salud(puerto)
    app.run_polling()


if __name__ == "__main__":
    main()
