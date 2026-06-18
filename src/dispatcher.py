"""Dispatcher: punto de entrada del bot, aislado completamente de Telegram.

Contrato: recibe texto + user_id + BD + cliente LLM + gestor de estado
→ devuelve texto de respuesta.

El estado conversacional (flujos a medias) vive en `GestorEstado`:
- Si hay flujo activo para ese user_id, se continúa el flujo.
- Si no, se clasifica la intención con el LLM y se enruta al handler.
"""

from __future__ import annotations

from datetime import date

from src import handlers
from src.estado import GestorEstado
from src.llm import LLMError
from src.presentacion import respuesta_sistema_caido

_estado_global = GestorEstado()


def procesar_mensaje(
    mensaje: str,
    user_id: int,
    conn,
    cliente_llm,
    hoy: date | None = None,
    *,
    estado: GestorEstado | None = None,
) -> str:
    """Procesa un mensaje y devuelve la respuesta para el usuario.

    `hoy` es inyectable para tests; si es None usa `date.today()`.
    `estado` es inyectable para tests; si es None usa el singleton global.
    """
    if hoy is None:
        hoy = date.today()
    if estado is None:
        estado = _estado_global

    # 1. Flujo conversacional activo — continuar sin llamar al LLM
    flujo_activo = estado.get(user_id)
    if flujo_activo:
        return _continuar_flujo(flujo_activo, mensaje, user_id, estado, conn, hoy, cliente_llm)

    # 2. Sin flujo: clasificar intención + extraer datos con LLM (una llamada).
    # El LLM solo interpreta; quién ejecuta/confirma/borra lo decide este código.
    try:
        analisis = cliente_llm.analizar_mensaje(mensaje)
    except LLMError:
        return respuesta_sistema_caido()

    intencion = analisis["intencion"]
    datos = analisis.get("datos") or {}

    if intencion == "consultar_alimento":
        return handlers.consultar_alimento(
            datos.get("busqueda"), conn, hoy, datos.get("ubicacion")
        )

    if intencion == "consultar_medicamento":
        return handlers.consultar_medicamento(datos.get("sintoma"), conn, hoy)

    if intencion == "anadir_alimento":
        return handlers.iniciar_anadir_alimento(
            datos, user_id, estado, conn, cliente_llm, hoy
        )

    if intencion == "anadir_medicamento":
        return handlers.iniciar_anadir_medicamento(
            datos, user_id, estado, conn, cliente_llm, hoy
        )

    if intencion == "quitar":
        return handlers.iniciar_quitar(datos, user_id, estado, conn, hoy)

    return handlers.no_entendido()


def _continuar_flujo(
    flujo_activo: dict,
    mensaje: str,
    user_id: int,
    estado: GestorEstado,
    conn,
    hoy: date,
    cliente_llm,
) -> str:
    flujo = flujo_activo["flujo"]
    paso = flujo_activo["paso"]
    datos = flujo_activo["datos"]

    if flujo == "anadir_alimento":
        return handlers.continuar_anadir_alimento(
            mensaje, user_id, estado, conn, paso, datos,
            cliente_llm=cliente_llm, hoy=hoy,
        )

    if flujo == "anadir_medicamento":
        return handlers.continuar_anadir_medicamento(
            mensaje, user_id, estado, conn, paso, datos
        )

    if flujo == "quitar":
        return handlers.continuar_quitar(mensaje, user_id, estado, conn, datos)

    # Flujo desconocido: limpiar y responder
    estado.limpiar(user_id)
    return handlers.no_entendido()
