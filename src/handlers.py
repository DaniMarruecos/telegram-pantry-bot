"""Handlers de cada intención. Cada uno recibe los datos necesarios y devuelve
un string con la respuesta para el usuario.

Fase 1 — lectura: consultar_alimento, consultar_medicamento, no_entendido.
Fase 2 — escritura: iniciar/continuar para anadir_alimento, anadir_medicamento y quitar.
"""
from __future__ import annotations

import math
import string
from datetime import date

from src import db, fechas, presentacion
from src.llm import LLMError

CONFIRMACIONES = {"sí", "si", "dale", "ok", "confirmo", "claro", "adelante", "venga", "yes"}

# Signos que el usuario puede añadir alrededor de una confirmación ("Si!", "¡sí!", "ok.")
_SIGNOS_CONFIRMACION = string.punctuation + "¡¿"


def _es_confirmacion(mensaje: str) -> bool:
    limpio = mensaje.strip().strip(_SIGNOS_CONFIRMACION).strip().lower()
    return limpio in CONFIRMACIONES


# ---------------------------------------------------------------------------
# Lectura (Fase 1)
# ---------------------------------------------------------------------------

def consultar_alimento(termino: str | None, conn, hoy: date) -> str:
    """Responde a '¿hay pollo?' o '¿qué tengo en el congelador?'."""
    if termino:
        filas = db.buscar_alimentos(conn, termino)
        items = _filas_a_items(filas, conn, hoy)
        return presentacion.respuesta_consultar_alimento(items, termino)

    filas = db.listar_alimentos(conn)
    items = _filas_a_items(filas, conn, hoy)
    por_categoria: dict[str, list] = {}
    for fila, estado in items:
        cat = fila["categoria"] or ""
        por_categoria.setdefault(cat, []).append((fila, estado))
    return presentacion.respuesta_listar_alimentos(por_categoria)


def consultar_medicamento(sintoma: str | None, conn, hoy: date) -> str:
    """Responde a '¿tengo algo para el dolor?'"""
    if not sintoma:
        return presentacion.respuesta_no_entendido()
    filas = db.buscar_medicamentos_por_sintoma(conn, sintoma)
    return presentacion.respuesta_consultar_medicamento(filas, sintoma, hoy)


def no_entendido() -> str:
    return presentacion.respuesta_no_entendido()


# ---------------------------------------------------------------------------
# Escritura: añadir alimento (Fase 2)
# ---------------------------------------------------------------------------

def iniciar_anadir_alimento(datos_llm: dict, user_id: int, estado, conn, cliente_llm, hoy: date) -> str:
    """Arranca el flujo de añadir alimento.

    `datos_llm` viene ya extraído por `analizar_mensaje` (tool calling estricto):
    nombre, cantidad, unidad, fecha_caduca. Si se puede resolver en un paso (hay
    fecha o el LLM no sabe estimar) → responde y termina. Si necesita
    confirmación → guarda estado.
    """
    try:
        nombre = datos_llm["nombre"]
        cantidad = max(1, datos_llm.get("cantidad") or 1)
        unidad = datos_llm.get("unidad")
        fecha_caduca_str = datos_llm.get("fecha_caduca")

        categoria = cliente_llm.inferir_categoria(nombre)

        if fecha_caduca_str:
            # Fecha explícita: calcular meses y guardar regla si no existe.
            # Se muestra la fecha que el sistema calculará (hoy + meses), no la
            # literal del usuario, para que sea consistente con consultas futuras.
            fecha_cad = date.fromisoformat(fecha_caduca_str)
            meses = max(1, math.ceil((fecha_cad - hoy).days / 30))
            if db.get_meses_regla(conn, categoria) is None:
                db.set_regla(conn, categoria, meses)
            db.add_alimento(conn, nombre, hoy, cantidad, unidad, categoria)
            fecha_mostrar = fechas.sumar_meses(hoy, meses)
            return presentacion.respuesta_alimento_añadido(nombre, cantidad, unidad, fecha_mostrar)

        # Sin fecha: buscar o pedir estimación al LLM
        meses = db.get_meses_regla(conn, categoria)
        if meses is None:
            meses = cliente_llm.estimar_meses(categoria)
            if meses is None:
                db.add_alimento(conn, nombre, hoy, cantidad, unidad, categoria)
                return presentacion.respuesta_alimento_sin_fecha(nombre)
            db.set_regla(conn, categoria, meses)

        fecha_cad_est = fechas.sumar_meses(hoy, meses)
        estado.set(user_id, "anadir_alimento", "esperando_confirmacion", {
            "nombre": nombre,
            "cantidad": cantidad,
            "unidad": unidad,
            "categoria": categoria,
            "fecha_cong": hoy.isoformat(),
        })
        return presentacion.respuesta_confirmar_alimento(nombre, meses, fecha_cad_est)

    except LLMError:
        return presentacion.respuesta_sistema_caido()


def continuar_anadir_alimento(mensaje: str, user_id: int, estado, conn, datos: dict) -> str:
    """Continuación del flujo: el usuario responde a '¿Correcto?'"""
    if _es_confirmacion(mensaje):
        db.add_alimento(
            conn,
            datos["nombre"],
            date.fromisoformat(datos["fecha_cong"]),
            datos["cantidad"],
            datos.get("unidad"),
            datos.get("categoria"),
        )
        estado.limpiar(user_id)
        return presentacion.respuesta_alimento_añadido_confirmado()
    estado.limpiar(user_id)
    return presentacion.respuesta_cancelado()


# ---------------------------------------------------------------------------
# Escritura: añadir medicamento (Fase 2)
# ---------------------------------------------------------------------------

def iniciar_anadir_medicamento(datos_llm: dict, user_id: int, estado, conn, cliente_llm, hoy: date) -> str:
    """Arranca el flujo de añadir medicamento. `datos_llm` viene ya extraído
    por `analizar_mensaje`: nombre, cantidad, dosis."""
    try:
        nombre = datos_llm["nombre"]
        cantidad = max(1, datos_llm.get("cantidad") or 1)
        dosis = datos_llm.get("dosis")
        desc = cliente_llm.describir_medicamento(nombre, dosis)
    except LLMError:
        return presentacion.respuesta_sistema_caido()

    datos_base = {
        "nombre": nombre,
        "cantidad": cantidad,
        "dosis": dosis,
        "categorias": desc.get("categorias") or "",
        "para_que_sirve": desc.get("para_que_sirve"),
        "fecha_entrada": hoy.isoformat(),
    }

    if desc.get("para_que_sirve"):
        estado.set(user_id, "anadir_medicamento", "esperando_confirmacion_descripcion", datos_base)
        return presentacion.respuesta_confirmar_medicamento(nombre, dosis, desc["para_que_sirve"])

    estado.set(user_id, "anadir_medicamento", "esperando_descripcion_manual", datos_base)
    return presentacion.respuesta_pedir_descripcion_medicamento(nombre)


def continuar_anadir_medicamento(mensaje: str, user_id: int, estado, conn, paso: str, datos: dict) -> str:
    """Continuación del flujo de añadir medicamento según el paso activo."""
    if paso == "esperando_confirmacion_descripcion":
        if _es_confirmacion(mensaje):
            estado.set(user_id, "anadir_medicamento", "esperando_fecha_caducidad", datos)
            return presentacion.respuesta_pedir_fecha_caducidad()
        estado.limpiar(user_id)
        return presentacion.respuesta_cancelado()

    if paso == "esperando_descripcion_manual":
        if mensaje.strip().lower() != "saltar":
            datos = {**datos, "para_que_sirve": mensaje.strip(), "categorias": ""}
        estado.set(user_id, "anadir_medicamento", "esperando_fecha_caducidad", datos)
        return presentacion.respuesta_pedir_fecha_caducidad()

    if paso == "esperando_fecha_caducidad":
        fecha_cad = _parsear_fecha_mm_aaaa(mensaje.strip())
        if fecha_cad is None:
            return presentacion.respuesta_fecha_invalida()
        db.add_medicamento(
            conn,
            datos["nombre"],
            fecha_cad,
            date.fromisoformat(datos["fecha_entrada"]),
            cantidad=datos["cantidad"],
            dosis=datos.get("dosis"),
            categorias=datos.get("categorias") or None,
            para_que_sirve=datos.get("para_que_sirve"),
        )
        estado.limpiar(user_id)
        return presentacion.respuesta_medicamento_añadido(
            datos["nombre"], datos.get("dosis"), datos["cantidad"], fecha_cad
        )

    # Paso desconocido
    estado.limpiar(user_id)
    return no_entendido()


# ---------------------------------------------------------------------------
# Escritura: quitar (Fase 2)
# ---------------------------------------------------------------------------

def iniciar_quitar(datos_llm: dict, user_id: int, estado, conn, hoy: date) -> str:
    """Arranca el flujo de quitar alimento/medicamento. `datos_llm` viene ya
    extraído por `analizar_mensaje`: items=[{nombre, cantidad|None}]."""
    items = [
        it for it in (datos_llm.get("items") or [])
        if isinstance(it, dict) and (it.get("nombre") or "").strip()
    ]
    if not items:
        # El LLM respondió bien pero no identificó items: no es "sistema caído".
        return no_entendido()

    operaciones = []
    for item in items:
        nombre = item["nombre"].strip()
        cantidad_pedir = item.get("cantidad")  # None = quitar todo
        # Un negativo/cero aquí AUMENTARÍA el stock (cant_actual - negativo):
        # se normaliza a None (quitar todo), como hacía el parseo antiguo.
        if not isinstance(cantidad_pedir, int) or isinstance(cantidad_pedir, bool) \
                or cantidad_pedir < 1:
            cantidad_pedir = None

        # Buscar en alimentos primero, luego en medicamentos
        filas = db.buscar_alimentos(conn, nombre)
        tipo = "alimento"
        if not filas:
            filas = db.buscar_medicamentos_por_nombre(conn, nombre)
            tipo = "medicamento"

        if not filas:
            return presentacion.respuesta_no_encontrado_para_quitar(nombre)
        if len(filas) > 1:
            return presentacion.respuesta_ambiguo_para_quitar(nombre)

        fila = filas[0]
        cant_actual = fila["cantidad"]
        unidad = fila["unidad"] if tipo == "alimento" else None

        if cantidad_pedir is None or cantidad_pedir >= cant_actual:
            nueva_cantidad = 0
        else:
            nueva_cantidad = cant_actual - cantidad_pedir

        operaciones.append({
            "tipo": tipo,
            "id": fila["id"],
            "nombre": fila["nombre"],
            "unidad": unidad,
            "cantidad_actual": cant_actual,
            "nueva_cantidad": nueva_cantidad,
        })

    estado.set(user_id, "quitar", "esperando_confirmacion", {"operaciones": operaciones})

    if len(operaciones) == 1:
        op = operaciones[0]
        if op["nueva_cantidad"] == 0:
            return presentacion.respuesta_confirmar_quitar_ultimo(op["nombre"], op.get("unidad"))
        return presentacion.respuesta_confirmar_quitar_uno(
            op["nombre"], op.get("unidad"), op["nueva_cantidad"]
        )
    return presentacion.respuesta_confirmar_quitar_varios(operaciones)


def continuar_quitar(mensaje: str, user_id: int, estado, conn, datos: dict) -> str:
    """Continuación del flujo de quitar tras la confirmación del usuario."""
    if not _es_confirmacion(mensaje):
        estado.limpiar(user_id)
        return presentacion.respuesta_cancelado()

    operaciones = datos["operaciones"]
    eliminados = 0
    for op in operaciones:
        if op["nueva_cantidad"] == 0:
            if op["tipo"] == "alimento":
                db.eliminar_alimento(conn, op["id"])
            else:
                db.eliminar_medicamento(conn, op["id"])
            eliminados += 1
        else:
            if op["tipo"] == "alimento":
                db.cambiar_cantidad_alimento(conn, op["id"], op["nueva_cantidad"])
            else:
                db.cambiar_cantidad_medicamento(conn, op["id"], op["nueva_cantidad"])

    estado.limpiar(user_id)

    if len(operaciones) > 1:
        return presentacion.respuesta_quitar_eliminados()
    if eliminados:
        return presentacion.respuesta_quitar_eliminado()
    return presentacion.respuesta_quitar_actualizado()


# ---------------------------------------------------------------------------
# Utilidades internas
# ---------------------------------------------------------------------------

def _filas_a_items(
    filas: list, conn, hoy: date
) -> list[tuple[dict, fechas.EstadoAlimento]]:
    items = []
    for fila in filas:
        categoria = fila["categoria"]
        meses_regla = db.get_meses_regla(conn, categoria) if categoria else None
        fecha_cong = date.fromisoformat(fila["fecha_congelacion"])
        est = fechas.estado_alimento(fecha_cong, hoy, meses_regla)
        items.append((fila, est))
    return items


def _parsear_fecha_mm_aaaa(texto: str) -> date | None:
    """Convierte 'MM/AAAA' al último día de ese mes. Devuelve None si no puede parsear."""
    try:
        partes = texto.strip().split("/")
        if len(partes) != 2:
            return None
        mes, anio = int(partes[0]), int(partes[1])
        if not (1 <= mes <= 12) or anio < 2000:
            return None
        return fechas.fin_de_mes(anio, mes)
    except (ValueError, TypeError):
        return None
