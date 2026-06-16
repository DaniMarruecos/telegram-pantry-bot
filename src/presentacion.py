"""Capa de presentación: convierte datos en texto español para el usuario.

Esta capa solo formatea — no consulta la BD ni llama al LLM. El handler le
pasa los datos ya preparados.

Formatos de referencia en `tecnico.md` §3.
"""

from __future__ import annotations

from datetime import date

from src.fechas import EstadoAlimento, estado_alimento


def _fecha_corta(d: date) -> str:
    """'12/04' — para mostrar fechas de congelación."""
    return d.strftime("%d/%m")


def _fecha_larga(d: date) -> str:
    """'31/08/2027' — para mostrar fechas de caducidad de medicamentos."""
    return d.strftime("%d/%m/%Y")


_NOMBRES_UBICACION = {
    "congelador": "el congelador",
    "frigo": "el frigo",
    "despensa": "la despensa",
}


def _nombre_lugar(ubicacion: str | None) -> str | None:
    """'el congelador'/'el frigo'/'la despensa', o None si no se especificó."""
    return _NOMBRES_UBICACION.get(ubicacion) if ubicacion else None


# --- Alimentos --------------------------------------------------------------


def linea_alimento(fila: dict, estado: EstadoAlimento) -> str:
    """Una línea de texto para un alimento."""
    nombre = fila["nombre"]
    cantidad = fila["cantidad"]
    unidad = fila["unidad"] or "unidad/es"
    fecha_cong = date.fromisoformat(fila["fecha_entrada"])
    ubicacion = (
        fila["ubicacion"]
        if "ubicacion" in fila.keys() and fila["ubicacion"]
        else "congelador"
    )

    if ubicacion == "frigo":
        partes = [
            f"· {nombre} ({cantidad} {unidad}) — frigo {_fecha_corta(fecha_cong)}"
        ]
        if not estado.tiene_regla:
            partes.append("(sin caducidad)")
        elif estado.superado:
            partes.append("⚠️ caducado")
        else:
            dias = estado.dias_restantes
            if dias == 0:
                partes.append("caduca hoy ⚠️")
            elif dias <= 2:
                partes.append(f"caduca en {dias} día/s ⚠️")
            else:
                partes.append(f"caduca en {dias} día/s")
    elif ubicacion == "despensa":
        partes = [
            f"· {nombre} ({cantidad} {unidad}) — despensa {_fecha_corta(fecha_cong)}"
        ]
        if not estado.tiene_regla:
            partes.append("(sin estimación de caducidad)")
        elif estado.superado:
            partes.append("⚠️ tiempo estimado superado")
        else:
            meses_r = round(estado.dias_restantes / 30)
            if meses_r <= 0:
                partes.append("caduca esta semana (estimado)")
            elif meses_r == 1:
                partes.append("1 mes restante estimado")
            else:
                partes.append(f"{meses_r} meses restantes estimados")
    else:
        partes = [
            f"· {nombre} ({cantidad} {unidad}) — congelado {_fecha_corta(fecha_cong)}"
        ]
        if not estado.tiene_regla:
            partes.append("(sin estimación de caducidad)")
        elif estado.superado:
            partes.append("⚠️ tiempo estimado superado")
        else:
            meses_r = round(estado.dias_restantes / 30)
            if meses_r <= 0:
                partes.append("caduca esta semana (estimado)")
            elif meses_r == 1:
                partes.append("1 mes restante estimado")
            else:
                partes.append(f"{meses_r} meses restantes estimados")

    return ", ".join(partes)


def respuesta_consultar_alimento(
    items: list[tuple[dict, EstadoAlimento]],
    termino: str | None,
    ubicacion: str | None = None,
) -> str:
    """Respuesta completa para una consulta de alimento.

    `items` es una lista de (fila_db, EstadoAlimento). Si está vacía, devuelve
    "no tengo nada". `ubicacion` (si se preguntó por un sitio concreto) ajusta
    el texto: "en el frigo" en vez de "en el congelador".
    """
    if not items:
        lugar = _nombre_lugar(ubicacion) or "el congelador"
        if termino:
            return f'No tengo ningún "{termino}" en {lugar}.'
        return f"{lugar[0].upper()}{lugar[1:]} está vacío."

    lineas = [linea_alimento(f, e) for f, e in items]
    return "Sí:\n" + "\n".join(lineas)


def respuesta_listar_alimentos(
    items_por_categoria: dict[str, list[tuple[dict, EstadoAlimento]]],
    ubicacion: str | None = None,
) -> str:
    """Respuesta agrupada por categoría para 'qué tengo en el congelador'."""
    if not items_por_categoria:
        lugar = _nombre_lugar(ubicacion) or "el congelador"
        return f"{lugar[0].upper()}{lugar[1:]} está vacío."

    bloques = []
    for categoria, items in items_por_categoria.items():
        nombre_cat = categoria.capitalize() if categoria else "Sin categoría"
        lineas = [linea_alimento(f, e) for f, e in items]
        bloques.append(f"{nombre_cat}:\n" + "\n".join(lineas))
    return "\n\n".join(bloques)


# --- Medicamentos -----------------------------------------------------------


def linea_medicamento(fila: dict, hoy: date) -> str:
    """Una línea de texto para un medicamento. Ejemplos:
    · Ibuprofeno 600mg (2 cajas) — caduca 31/08/2027
    · Paracetamol 1g (1 caja) — caduca 31/03/2026 ⚠️ caducado
    """
    nombre = fila["nombre"]
    dosis = f" {fila['dosis']}" if fila["dosis"] else ""
    cantidad = fila["cantidad"]
    fecha_cad = date.fromisoformat(fila["fecha_caducidad"])

    linea = f"· {nombre}{dosis} ({cantidad} caja/s) — caduca {_fecha_larga(fecha_cad)}"
    if fecha_cad < hoy:
        dias = (hoy - fecha_cad).days
        linea += f" ⚠️ caducado hace {dias} día/s"
    return linea


def respuesta_consultar_medicamento(
    filas: list[dict],
    sintoma: str | None,
    hoy: date,
) -> str:
    if not filas:
        if sintoma:
            return f'No tengo nada para "{sintoma}" en el botiquín.'
        return "El botiquín está vacío."

    lineas = [linea_medicamento(f, hoy) for f in filas]
    return "Sí:\n" + "\n".join(lineas)


# --- Flujo: añadir alimento -------------------------------------------------


def respuesta_confirmar_alimento(nombre: str, meses: int, fecha_cad_est: date) -> str:
    """Pide confirmación antes de guardar: 'Para X estimo N meses — caduca dd/mm/yyyy. ¿Correcto?'"""
    return (
        f"Para {nombre} estimo {meses} mes{'es' if meses != 1 else ''} "
        f"— caduca {_fecha_larga(fecha_cad_est)}. ¿Correcto?"
    )


def respuesta_alimento_añadido(
    nombre: str,
    cantidad: int,
    unidad: str | None,
    fecha_cad: date | None = None,
) -> str:
    u = unidad or "unidad/es"
    base = f"Añadido: {cantidad} {u} de {nombre}"
    if fecha_cad:
        return f"{base}, caduca {_fecha_larga(fecha_cad)}. ✓"
    return f"{base}. ✓"


def respuesta_alimento_añadido_confirmado() -> str:
    return "Añadido. ✓"


def respuesta_alimento_sin_fecha(nombre: str) -> str:
    return f"Añadido sin fecha de caducidad ({nombre}). Ya te encargas tú. ✓"


def respuesta_pedir_fecha_caducidad_frigo(nombre: str) -> str:
    return f"Añadido al frigo ({nombre}). ¿Qué caducidad tiene (ej. 24/06)?"


def respuesta_fecha_invalida_frigo() -> str:
    return "No entendí la fecha. Escribe el formato día/mes (ej: 24/06)."


def respuesta_alimento_añadido_frigo(
    nombre: str,
    cantidad: int,
    unidad: str | None,
    fecha_cad: date,
) -> str:
    u = unidad or "unidad/es"
    return f"Añadido al frigo: {cantidad} {u} de {nombre}, caduca {_fecha_corta(fecha_cad)}. ✓"


# --- Flujo: añadir medicamento ----------------------------------------------


def respuesta_confirmar_medicamento(
    nombre: str, dosis: str | None, descripcion: str
) -> str:
    d = f" {dosis}" if dosis else ""
    return f"{nombre}{d}: {descripcion}. ¿Correcto?"


def respuesta_pedir_descripcion_medicamento(nombre: str) -> str:
    return (
        f'No encontré información sobre {nombre}. ¿Para qué sirve? (o escribe "saltar")'
    )


def respuesta_pedir_fecha_caducidad() -> str:
    return "¿Cuándo caduca? (ej: 08/2027)"


def respuesta_medicamento_añadido(
    nombre: str, dosis: str | None, cantidad: int, fecha_cad: date
) -> str:
    d = f" {dosis}" if dosis else ""
    return f"Añadido: {cantidad} caja/s de {nombre}{d}, caduca {_fecha_larga(fecha_cad)}. ✓"


# --- Flujo: quitar ----------------------------------------------------------


def respuesta_confirmar_quitar_uno(
    nombre: str, unidad: str | None, nueva_cantidad: int
) -> str:
    u = unidad or "unidad/es"
    return f"Quedará {nueva_cantidad} {u} de {nombre}. ¿Confirmas?"


def respuesta_confirmar_quitar_ultimo(nombre: str, unidad: str | None) -> str:
    u = unidad or "unidad/es"
    return f"Es el último/a {u} de {nombre}. Se eliminará del registro. ¿Confirmas?"


def respuesta_confirmar_quitar_varios(
    operaciones: list[dict],
) -> str:
    lineas = []
    for op in operaciones:
        nombre = op["nombre"]
        u = op.get("unidad") or "unidad/es"
        cant = op["cantidad_actual"]
        lineas.append(f"· {nombre} ({cant} {u})")
    return "Voy a eliminar:\n" + "\n".join(lineas) + "\n¿Confirmas?"


def respuesta_quitar_actualizado() -> str:
    return "Actualizado. ✓"


def respuesta_quitar_eliminado() -> str:
    return "Eliminado. ✓"


def respuesta_quitar_eliminados() -> str:
    return "Eliminados. ✓"


def respuesta_cancelado() -> str:
    return "Vale, cancelado."


def respuesta_no_encontrado_para_quitar(
    nombre: str, ubicacion: str | None = None
) -> str:
    if ubicacion:
        return f'No encontré "{nombre}" en {_nombre_lugar(ubicacion)}.'
    return f'No encontré "{nombre}" en el congelador ni en el botiquín.'


def respuesta_ambiguo_para_quitar(nombre: str) -> str:
    return f'Encontré varios "{nombre}". Sé más específico (por ejemplo, indica la fecha o la cantidad).'


def respuesta_fecha_invalida() -> str:
    return "No entendí la fecha. Escribe el formato MM/AAAA (ej: 08/2027)."


# --- Respuestas genéricas ---------------------------------------------------


def respuesta_no_entendido() -> str:
    return (
        "No entendí eso. Puedo ayudarte con:\n"
        "· Añadir alimentos o medicamentos\n"
        '· Consultar qué hay ("¿hay pollo?", "¿tengo algo para el dolor?")\n'
        '· Quitar cosas ("quita la merluza")'
    )


def respuesta_sistema_caido() -> str:
    return "Sistema caído, vuelve a intentarlo."


# --- Alertas del scheduler --------------------------------------------------


def alerta_alimento(fila: dict, hoy: date, meses: int = 0) -> str:
    """Texto para la alerta diaria de un alimento próximo a caducar o ya superado.

    Para frigo: `meses` se ignora (usa fecha_caducidad del propio item).
    Para congelador: `meses` es obligatorio (regla de categoría).
    """
    nombre = fila["nombre"]
    cantidad = fila["cantidad"]
    unidad = fila["unidad"] or "unidad/es"
    ubicacion = (
        fila["ubicacion"]
        if "ubicacion" in fila.keys() and fila["ubicacion"]
        else "congelador"
    )
    fecha_cong = date.fromisoformat(fila["fecha_entrada"])

    if ubicacion == "frigo":
        fecha_cad_str = (
            fila["fecha_caducidad"] if "fecha_caducidad" in fila.keys() else None
        )
        if not fecha_cad_str:
            return ""
        fecha_cad = date.fromisoformat(fecha_cad_str)
        dias_restantes = (fecha_cad - hoy).days
        if dias_restantes < 0:
            return f"⚠️ {nombre} ({cantidad} {unidad}) en el frigo está caducado."
        if dias_restantes == 0:
            return f"⚠️ {nombre} ({cantidad} {unidad}) en el frigo caduca hoy."
        return f"⚠️ {nombre} ({cantidad} {unidad}) en el frigo caduca mañana."

    estado = estado_alimento(fecha_cong, hoy, meses)
    if estado.superado:
        return f"⚠️ {nombre} ({cantidad} {unidad}): tiempo estimado de congelación superado."
    dias = estado.dias_restantes
    return f"⚠️ {nombre} ({cantidad} {unidad}): caduca en aproximadamente {dias} día/s."


def alerta_alimento_caducado(fila: dict) -> str:
    """Texto para la alerta de caducado con sugerencia de quitar (segunda alerta)."""
    nombre = fila["nombre"]
    cantidad = fila["cantidad"]
    unidad = fila["unidad"] or "unidad/es"
    return (
        f"⚠️ {nombre} ({cantidad} {unidad}) en el frigo ha caducado. "
        f"Si quieres, dime 'quita {nombre}' y lo elimino."
    )


def alerta_medicamento(fila: dict) -> str:
    """Texto para la alerta diaria de un medicamento que caduca hoy."""
    nombre = fila["nombre"]
    dosis = f" {fila['dosis']}" if fila["dosis"] else ""
    cantidad = fila["cantidad"]
    return f"⚠️ {nombre}{dosis} ({cantidad} caja/s) caduca hoy."
