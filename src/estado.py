"""Gestor de estado conversacional en memoria.

El estado vive en un diccionario Python indexado por user_id. Si el bot
reinicia, los flujos a medias se pierden — el usuario reintenta (aceptable
para 2 usuarios, per tecnico.md §2).

Timeout: 10 minutos sin actividad → el estado se limpia.
"""

from __future__ import annotations

import time
from threading import Lock

TIMEOUT_SEGUNDOS = 600


class GestorEstado:
    def __init__(self, timeout: int = TIMEOUT_SEGUNDOS):
        self._estados: dict[int, dict] = {}
        self._lock = Lock()
        self._timeout = timeout

    def get(self, user_id: int) -> dict | None:
        """Devuelve el estado activo del usuario, o None si no hay flujo o expiró."""
        with self._lock:
            e = self._estados.get(user_id)
            if e is None:
                return None
            if time.monotonic() - e["timestamp"] > self._timeout:
                del self._estados[user_id]
                return None
            return e

    def set(
        self, user_id: int, flujo: str, paso: str, datos: dict | None = None
    ) -> None:
        """Guarda (o actualiza) el estado de un flujo conversacional."""
        with self._lock:
            self._estados[user_id] = {
                "flujo": flujo,
                "paso": paso,
                "datos": datos or {},
                "timestamp": time.monotonic(),
            }

    def limpiar(self, user_id: int) -> None:
        """Elimina el estado del usuario (flujo completado o cancelado)."""
        with self._lock:
            self._estados.pop(user_id, None)
