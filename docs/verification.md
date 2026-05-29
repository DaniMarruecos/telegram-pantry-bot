# Verificación

> Qué cuenta como "correcto" y cómo se prueba. Es el sensor de calidad del harness.

## Principio: el LLM se stubea, nunca se llama de verdad en tests

Toda llamada al LLM pasa por `src/llm.py`. En tests se sustituye por un doble que devuelve
respuestas fijas (ver `tests/conftest.py`, fixture `fake_llm`). Así los tests son **gratis,
rápidos y deterministas**. La calidad real del prompt se evalúa aparte, a mano.

## Qué testear por capa

| Capa | Cómo se prueba | Ejemplos |
|---|---|---|
| **Fechas** (`fechas.py`) | Unit puro, sin nada externo | "fin de mes" de 08/2026 = 31/08; alerta a 7 días; estimación 3 meses por defecto |
| **BD** (`db.py`) | SQLite en memoria (`:memory:`) | añadir/quitar item, "quita uno de dos" deja cantidad correcta, matching difuso con LIKE |
| **Intención** (clasificación) | Fixtures con `fake_llm` | "¿hay pollo?" → consultar_alimento; "quita la merluza" → quitar |
| **Flujos conversacionales** | Estado simulado + `fake_llm` | añadir sin fecha pide caducidad; borrar pide confirmación |

## Definición de "hecho" para una feature
1. Tests verdes (el hook `PostToolUse` los corre al editar `.py`).
2. Respeta los invariantes de `CLAUDE.md` (confirmación antes de borrar, LLM caído, etc.).
3. Resumen movido a `progress/history.md`.

## Correr los tests a mano
```
.venv\Scripts\python.exe -m pytest -q
```
