"""Scheduler de alertas diarias.

El job `enviar_alertas` se registra en la JobQueue de python-telegram-bot
(que usa APScheduler internamente). Corre en el mismo proceso, en hilo de
fondo, a la hora configurada en la BD (config 'hora_alertas').

La parte testable es `recopilar_alertas`: síncrona, sin Telegram.
"""

from __future__ import annotations

import asyncio
import logging
import os
import sqlite3
import tempfile
import urllib.request
from datetime import date, datetime, time
from zoneinfo import ZoneInfo

from src import db, fechas, presentacion

logger = logging.getLogger(__name__)

_MADRID = ZoneInfo("Europe/Madrid")


def recopilar_alertas(conn, hoy: date) -> list[tuple[str, int, str]]:
    """Detecta alertas pendientes, las marca como enviadas y devuelve
    una lista de (texto_mensaje, id_item, tipo).

    tipo es 'alimento', 'alimento_caducado' o 'medicamento'.
    """
    resultados: list[tuple[str, int, str]] = []

    for fila in db.alimentos_pendientes_alerta(conn):
        ubicacion = fila["ubicacion"] if "ubicacion" in fila.keys() and fila["ubicacion"] else "congelador"

        if ubicacion == "frigo":
            fecha_cad_str = fila["fecha_caducidad"] if "fecha_caducidad" in fila.keys() else None
            if not fecha_cad_str:
                continue
            fecha_cad = date.fromisoformat(fecha_cad_str)
            if fechas.toca_alerta_frigo(fecha_cad, hoy):
                texto = presentacion.alerta_alimento(fila, hoy)
                db.marcar_alerta_alimento(conn, fila["id"])
                resultados.append((texto, fila["id"], "alimento"))
            continue

        categoria = fila["categoria"]
        if not categoria:
            continue
        meses = db.get_meses_regla(conn, categoria)
        if meses is None:
            continue
        fecha_cong = date.fromisoformat(fila["fecha_entrada"])
        if fechas.toca_alerta_comida(fecha_cong, meses, hoy):
            texto = presentacion.alerta_alimento(fila, hoy, meses)
            db.marcar_alerta_alimento(conn, fila["id"])
            resultados.append((texto, fila["id"], "alimento"))

    for fila in db.alimentos_pendientes_alerta_caducado(conn):
        fecha_cad_str = fila["fecha_caducidad"]
        if not fecha_cad_str:
            continue
        fecha_cad = date.fromisoformat(fecha_cad_str)
        if fechas.alimento_caducado(fecha_cad, hoy):
            texto = presentacion.alerta_alimento_caducado(fila)
            db.marcar_alerta_caducado(conn, fila["id"])
            resultados.append((texto, fila["id"], "alimento_caducado"))

    for fila in db.medicamentos_pendientes_alerta(conn):
        fecha_cad = date.fromisoformat(fila["fecha_caducidad"])
        if fechas.toca_alerta_medicamento(fecha_cad, hoy):
            texto = presentacion.alerta_medicamento(fila)
            db.marcar_alerta_medicamento(conn, fila["id"])
            resultados.append((texto, fila["id"], "medicamento"))

    return resultados


def ping_healthcheck() -> bool:
    """Dead-man's switch: GET a `HEALTHCHECK_URL` (healthchecks.io o similar).

    Si la URL no está configurada, no hace nada. Si el ping falla, se loguea y
    se sigue: el envío de alertas NUNCA depende de que el monitor esté vivo.
    Devuelve True solo si el ping se hizo y respondió.
    """
    url = os.getenv("HEALTHCHECK_URL")
    if not url:
        return False
    try:
        with urllib.request.urlopen(url, timeout=10):
            pass
        return True
    except Exception:
        logger.warning("Ping al healthcheck fallido (el bot sigue normal)")
        return False


def crear_copia_db(conn, destino: str) -> None:
    """Copia consistente de la BD con la API de backup de SQLite.

    Copiar el fichero a pelo con la conexión abierta puede dar una copia
    corrupta; `Connection.backup` garantiza un snapshot íntegro.
    """
    dest = sqlite3.connect(destino)
    try:
        with dest:
            conn.backup(dest)
    finally:
        dest.close()


async def enviar_alertas(context) -> None:
    """Job diario: recoge alertas pendientes y las envía al chat autorizado."""
    conn = context.bot_data["conn"]
    chat_id = context.bot_data["chat_id"]
    hoy = datetime.now(_MADRID).date()

    alertas = recopilar_alertas(conn, hoy)
    for texto, _id, _tipo in alertas:
        await context.bot.send_message(chat_id=chat_id, text=texto)
    if alertas:
        logger.info("Enviadas %d alertas", len(alertas))

    # Dead-man's switch: el ping diario dice "el bot sigue vivo". Si deja de
    # llegar, healthchecks.io avisa por email. Va al final a propósito: solo
    # pinguea si el job entero corrió.
    await asyncio.to_thread(ping_healthcheck)


async def enviar_backup(context) -> None:
    """Job mensual: envía la BD como documento al chat autorizado.

    El backup queda en el historial de Telegram de la familia: restaurar es
    descargar el fichero y apuntarle DB_PATH. Sin infraestructura extra.
    """
    conn = context.bot_data["conn"]
    chat_id = context.bot_data["chat_id"]
    destino = os.path.join(
        tempfile.gettempdir(), f"casita-backup-{date.today().isoformat()}.db"
    )
    try:
        crear_copia_db(conn, destino)
        with open(destino, "rb") as f:
            await context.bot.send_document(
                chat_id=chat_id,
                document=f,
                filename=os.path.basename(destino),
                caption="📦 Backup mensual de la base de datos.",
            )
        logger.info("Backup mensual enviado")
    except Exception:
        # Un backup fallido no debe tumbar el scheduler; se reintenta el mes
        # que viene y el dead-man's switch sigue cubriendo la liveness.
        logger.exception("Fallo enviando el backup mensual")
    finally:
        try:
            os.remove(destino)
        except OSError:
            pass


def arrancar_scheduler(app, conn) -> None:
    """Registra los jobs en la JobQueue del bot: alertas (diario) y
    backup de la BD (mensual, día 1), ambos a la misma hora.

    Lee la hora de la BD (config 'hora_alertas', default '11:00').
    Zona horaria: Europe/Madrid.
    """
    hora_str = db.get_config(conn, "hora_alertas") or "11:00"
    hora, minuto = (int(x) for x in hora_str.split(":"))
    hora_envio = time(hora, minuto, tzinfo=_MADRID)
    app.job_queue.run_daily(enviar_alertas, time=hora_envio, name="alertas_diarias")
    app.job_queue.run_monthly(
        enviar_backup, when=hora_envio, day=1, name="backup_mensual"
    )
