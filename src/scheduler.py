"""Scheduler de alertas diarias.

El job `enviar_alertas` se registra en la JobQueue de python-telegram-bot
(que usa APScheduler internamente). Corre en el mismo proceso, en hilo de
fondo, a la hora configurada en la BD (config 'hora_alertas').

La parte testable es `recopilar_alertas`: síncrona, sin Telegram.
"""
from __future__ import annotations

import logging
from datetime import date, time
from zoneinfo import ZoneInfo

from src import db, fechas, presentacion

logger = logging.getLogger(__name__)

_MADRID = ZoneInfo("Europe/Madrid")


def recopilar_alertas(conn, hoy: date) -> list[tuple[str, int, str]]:
    """Detecta alertas pendientes, las marca como enviadas y devuelve
    una lista de (texto_mensaje, id_item, tipo).

    tipo es 'alimento' o 'medicamento'.
    """
    resultados: list[tuple[str, int, str]] = []

    for fila in db.alimentos_pendientes_alerta(conn):
        categoria = fila["categoria"]
        if not categoria:
            continue
        meses = db.get_meses_regla(conn, categoria)
        if meses is None:
            continue
        fecha_cong = date.fromisoformat(fila["fecha_congelacion"])
        if fechas.toca_alerta_comida(fecha_cong, meses, hoy):
            texto = presentacion.alerta_alimento(fila, meses, hoy)
            db.marcar_alerta_alimento(conn, fila["id"])
            resultados.append((texto, fila["id"], "alimento"))

    for fila in db.medicamentos_pendientes_alerta(conn):
        fecha_cad = date.fromisoformat(fila["fecha_caducidad"])
        if fechas.toca_alerta_medicamento(fecha_cad, hoy):
            texto = presentacion.alerta_medicamento(fila)
            db.marcar_alerta_medicamento(conn, fila["id"])
            resultados.append((texto, fila["id"], "medicamento"))

    return resultados


async def enviar_alertas(context) -> None:
    """Job diario: recoge alertas pendientes y las envía al chat autorizado."""
    conn = context.bot_data["conn"]
    chat_id = context.bot_data["chat_id"]
    hoy = date.today()

    alertas = recopilar_alertas(conn, hoy)
    for texto, _id, _tipo in alertas:
        await context.bot.send_message(chat_id=chat_id, text=texto)
    if alertas:
        logger.info("Enviadas %d alertas", len(alertas))


def arrancar_scheduler(app, conn) -> None:
    """Registra el job diario en la JobQueue del bot.

    Lee la hora de la BD (config 'hora_alertas', default '11:00').
    Zona horaria: Europe/Madrid.
    """
    hora_str = db.get_config(conn, "hora_alertas") or "11:00"
    hora, minuto = (int(x) for x in hora_str.split(":"))
    hora_envio = time(hora, minuto, tzinfo=_MADRID)
    app.job_queue.run_daily(enviar_alertas, time=hora_envio, name="alertas_diarias")
