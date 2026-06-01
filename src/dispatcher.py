"""Dispatcher: punto de entrada del bot, aislado completamente de Telegram.

Contrato: recibe texto + user_id + BD + cliente LLM → devuelve texto de respuesta.
Telegram (o cualquier otra plataforma) llama a `procesar_mensaje` y muestra lo que
devuelve. No hay nada de Telegram aquí: eso lo hace `bot.py` (Fase 3).

El estado conversacional (flujos a medias, como añadir/quitar) se añade en la Fase 2.
"""
from __future__ import annotations

from datetime import date

from src import handlers
from src.llm import LLMError


def procesar_mensaje(
    mensaje: str,
    user_id: int,
    conn,
    cliente_llm,
    hoy: date | None = None,
) -> str:
    """Procesa un mensaje y devuelve la respuesta para el usuario.

    `hoy` es inyectable para tests; si es None usa `date.today()`.
    """
    if hoy is None:
        hoy = date.today()

    try:
        analisis = cliente_llm.analizar_mensaje(mensaje)
    except LLMError:
        from src.presentacion import respuesta_sistema_caido
        return respuesta_sistema_caido()

    intencion = analisis["intencion"]
    entidad = analisis.get("entidad")

    if intencion == "consultar_alimento":
        return handlers.consultar_alimento(entidad, conn, hoy)

    if intencion == "consultar_medicamento":
        return handlers.consultar_medicamento(entidad, conn, hoy)

    # Fase 2: anadir_alimento, anadir_medicamento, quitar.
    if intencion in ("anadir_alimento", "anadir_medicamento", "quitar"):
        return "Esta función llega pronto. De momento puedo consultar qué tienes."

    return handlers.no_entendido()
