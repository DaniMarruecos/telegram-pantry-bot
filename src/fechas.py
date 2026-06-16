"""Lógica de fechas: caducidad, antigüedad y disparo de alertas.

Funciones puras y deterministas (sin BD, sin LLM, sin reloj global): el `hoy`
se pasa siempre como argumento para poder testear sin parchear el tiempo.

Reglas que implementa (de `tecnico.md`):
- Medicinas: la caducidad se indica mes/año y se trata como **fin de mes**.
- Alimentos: la caducidad NO se almacena; se calcula como
  `fecha_entrada + meses` de la regla de su categoría.
- Alerta de comida: 7 días antes de la caducidad estimada.
- Alerta de medicina: el mismo día que caduca.

Esta capa solo calcula; el texto en español para el usuario vive en la capa
de presentación, no aquí.
"""

from __future__ import annotations

import calendar
from dataclasses import dataclass
from datetime import date


def fin_de_mes(anio: int, mes: int) -> date:
    """Último día del mes indicado. Las medicinas se guardan como mes/año y se
    tratan como el fin de ese mes (p. ej. 08/2027 -> 2027-08-31)."""
    ultimo = calendar.monthrange(anio, mes)[1]
    return date(anio, mes, ultimo)


def sumar_meses(fecha: date, meses: int) -> date:
    """Suma `meses` a `fecha`, recortando el día al último válido del mes
    resultante (31/01 + 1 mes = 28/02; no desborda a marzo)."""
    total = fecha.month - 1 + meses
    anio = fecha.year + total // 12
    mes = total % 12 + 1
    dia = min(fecha.day, calendar.monthrange(anio, mes)[1])
    return date(anio, mes, dia)


def caducidad_estimada(fecha_entrada: date, meses: int) -> date:
    """Caducidad estimada de un alimento = fecha de congelación + meses de la
    regla de su categoría. Se calcula en runtime, no se almacena."""
    return sumar_meses(fecha_entrada, meses)


def meses_transcurridos(desde: date, hoy: date) -> int:
    """Meses completos transcurridos entre `desde` y `hoy` (cuánto lleva
    congelado algo). Nunca negativo."""
    meses = (hoy.year - desde.year) * 12 + (hoy.month - desde.month)
    if hoy.day < desde.day:
        meses -= 1
    return max(meses, 0)


def dias_hasta(fecha: date, hoy: date) -> int:
    """Días desde `hoy` hasta `fecha`. Negativo si ya pasó, 0 si es hoy."""
    return (fecha - hoy).days


def toca_alerta_comida(fecha_entrada: date, meses: int, hoy: date) -> bool:
    """True si la caducidad estimada cae en 7 días o menos (incluido ya pasada).
    El scheduler lo evalúa a diario; el flag `alerta_7dias_enviada` evita repetir."""
    return dias_hasta(caducidad_estimada(fecha_entrada, meses), hoy) <= 7


def toca_alerta_medicamento(fecha_caducidad: date, hoy: date) -> bool:
    """True el mismo día que caduca el medicamento (tecnico.md §alertas)."""
    return fecha_caducidad == hoy


def medicamento_caducado(fecha_caducidad: date, hoy: date) -> bool:
    """True si el medicamento ya está caducado (su fin de mes quedó atrás)."""
    return fecha_caducidad < hoy


def toca_alerta_frigo(fecha_cad: date, hoy: date) -> bool:
    """True si la caducidad del frigo cae en 1 día o menos (incluida ya caducada).
    Umbral <=1 (no ==1): sobrevive días en que el bot no corrió."""
    return dias_hasta(fecha_cad, hoy) <= 1


def alimento_caducado(fecha_cad: date, hoy: date) -> bool:
    """True si el alimento del frigo ya ha caducado (fecha_cad antes de hoy)."""
    return dias_hasta(fecha_cad, hoy) < 0


@dataclass(frozen=True)
class EstadoAlimento:
    """Estado de caducidad de un alimento para mostrarlo en consultas.

    - `meses_congelado`: cuánto lleva congelado.
    - `tiene_regla`: si su categoría tiene regla de caducidad. Si no, no hay
      estimación ni alerta posibles.
    - `dias_restantes`: días hasta la caducidad estimada; None si no hay regla.
      Negativo si ya se superó.
    - `superado`: True si pasó la caducidad estimada.
    """

    meses_congelado: int
    tiene_regla: bool
    dias_restantes: int | None
    superado: bool


def estado_alimento(
    fecha_entrada: date, hoy: date, meses_regla: int | None
) -> EstadoAlimento:
    """Calcula el estado de caducidad de un alimento. `meses_regla` es None si
    su categoría no tiene regla (entonces no hay estimación ni alerta)."""
    meses_cong = meses_transcurridos(fecha_entrada, hoy)
    if meses_regla is None:
        return EstadoAlimento(meses_cong, False, None, False)
    restantes = dias_hasta(caducidad_estimada(fecha_entrada, meses_regla), hoy)
    return EstadoAlimento(meses_cong, True, restantes, restantes < 0)
