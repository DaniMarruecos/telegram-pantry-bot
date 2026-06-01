"""Handlers de cada intención. Cada uno recibe los datos necesarios y devuelve
un string con la respuesta para el usuario.

Fase 1 — solo lectura: consultar_alimento, consultar_medicamento, no_entendido.
Los handlers de escritura (añadir, quitar) se añaden en la Fase 2.
"""
from __future__ import annotations

from datetime import date

from src import db, fechas, presentacion


def consultar_alimento(termino: str | None, conn, hoy: date) -> str:
    """Responde a '¿hay pollo?' o '¿qué tengo en el congelador?'.

    - Con `termino`: búsqueda difusa por nombre/categoría.
    - Sin `termino` (None): lista todo el congelador agrupado por categoría.
    """
    if termino:
        filas = db.buscar_alimentos(conn, termino)
        items = _filas_a_items(filas, conn, hoy)
        return presentacion.respuesta_consultar_alimento(items, termino)

    # Lista completa agrupada por categoría.
    filas = db.listar_alimentos(conn)
    items = _filas_a_items(filas, conn, hoy)
    por_categoria: dict[str, list] = {}
    for fila, estado in items:
        cat = fila["categoria"] or ""
        por_categoria.setdefault(cat, []).append((fila, estado))
    return presentacion.respuesta_listar_alimentos(por_categoria)


def consultar_medicamento(sintoma: str | None, conn, hoy: date) -> str:
    """Responde a '¿tengo algo para el dolor?'

    Busca por síntoma en el campo `categorias` (LIKE). No llama al LLM.
    """
    if not sintoma:
        return presentacion.respuesta_no_entendido()
    filas = db.buscar_medicamentos_por_sintoma(conn, sintoma)
    return presentacion.respuesta_consultar_medicamento(filas, sintoma, hoy)


def no_entendido() -> str:
    return presentacion.respuesta_no_entendido()


# --- Utilidades internas ----------------------------------------------------

def _filas_a_items(
    filas: list, conn, hoy: date
) -> list[tuple[dict, fechas.EstadoAlimento]]:
    """Convierte filas de DB en pares (fila, EstadoAlimento) para presentación."""
    items = []
    for fila in filas:
        categoria = fila["categoria"]
        meses_regla = db.get_meses_regla(conn, categoria) if categoria else None
        fecha_cong = date.fromisoformat(fila["fecha_congelacion"])
        estado = fechas.estado_alimento(fecha_cong, hoy, meses_regla)
        items.append((fila, estado))
    return items
