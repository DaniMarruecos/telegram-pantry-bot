# Bitácora (append-only)

> Resúmenes de sesiones cerradas. Lo más reciente abajo. No se reescribe lo anterior.

---

## 2026-05-29 — Montaje del harness

Se inicializó el repo y la base del harness (dosis adaptada al tamaño del proyecto):
`CLAUDE.md`, `AGENTS.md`, `progress/`, `docs/`, `tests/` con LLM stubbeado, y un hook
`PostToolUse` que corre pytest al editar `.py`. Sin subagentes (ver tripwire en
`AGENTS.md`). Pendiente: empezar a construir el bot.

---

## 2026-06-01 — `src/fechas.py` (lógica de caducidad)

Primera pieza de código del bot. Funciones puras y deterministas (el `hoy` se pasa como
argumento): `fin_de_mes`, `sumar_meses`, `caducidad_estimada`, `meses_transcurridos`,
`dias_hasta`, `toca_alerta_comida` (≤7 días), `toca_alerta_medicamento` (== hoy),
`medicamento_caducado` y `estado_alimento` (dataclass `EstadoAlimento`). 29 tests con
casos borde (febrero/bisiesto, 31→fin de mes corto, límite exacto de 7 días). Suite
total: 32 verdes. Se añadió `pytest.ini` (pythonpath) y `src/__init__.py`.

Decisión: `fechas.py` solo calcula; el texto en español ("congelado hace 3 meses") se
deja para la capa de presentación. Pendiente: `src/db.py` (esquema + ops, con campo
`ubicacion` pensando en frigo). Commit aún pendiente.
