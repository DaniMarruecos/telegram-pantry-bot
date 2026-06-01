"""Capa de presentación: convierte datos en texto español para el usuario.

Esta capa solo formatea — no consulta la BD ni llama al LLM. El handler le
pasa los datos ya preparados.

Formatos de referencia en `tecnico.md` §3.
"""
from __future__ import annotations

from datetime import date

from src.fechas import EstadoAlimento, fin_de_mes


def _fecha_corta(d: date) -> str:
    """'12/04' — para mostrar fechas de congelación."""
    return d.strftime("%d/%m")


def _fecha_larga(d: date) -> str:
    """'31/08/2027' — para mostrar fechas de caducidad de medicamentos."""
    return d.strftime("%d/%m/%Y")


# --- Alimentos --------------------------------------------------------------

def linea_alimento(fila: dict, estado: EstadoAlimento) -> str:
    """Una línea de texto para un alimento. Ejemplos:
    · Pollo (2 filetes) — congelado 12/04, 1 mes restante estimado
    · Merluza (1 filete) — congelada 01/05 ⚠️ tiempo estimado superado
    · Kimchi casero (1 bote) — congelado 01/03 (sin estimación de caducidad)
    """
    nombre = fila["nombre"]
    cantidad = fila["cantidad"]
    unidad = fila["unidad"] or "unidad/es"
    fecha_cong = date.fromisoformat(fila["fecha_congelacion"])

    partes = [f"· {nombre} ({cantidad} {unidad}) — congelado {_fecha_corta(fecha_cong)}"]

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

    return ", ".join(partes[:1]) + (", ".join(partes[1:]) if len(partes) > 1 else "")


def respuesta_consultar_alimento(
    items: list[tuple[dict, EstadoAlimento]],
    termino: str | None,
) -> str:
    """Respuesta completa para una consulta de alimento.

    `items` es una lista de (fila_db, EstadoAlimento). Si está vacía, devuelve
    "no tengo nada".
    """
    if not items:
        if termino:
            return f'No tengo ningún "{termino}" en el congelador.'
        return "El congelador está vacío."

    lineas = [linea_alimento(f, e) for f, e in items]
    return "Sí:\n" + "\n".join(lineas)


def respuesta_listar_alimentos(
    items_por_categoria: dict[str, list[tuple[dict, EstadoAlimento]]],
) -> str:
    """Respuesta agrupada por categoría para 'qué tengo en el congelador'."""
    if not items_por_categoria:
        return "El congelador está vacío."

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
