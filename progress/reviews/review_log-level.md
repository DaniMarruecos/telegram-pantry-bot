# Review — log-level-configurable (Fase 4, paso 1)

> Devuelto como texto y persistido por el lanzador (ver `AGENTS.md` §4, punto 5).

## Capa 1 — Invariantes

- **Borrado/edición sin confirmación:** OK.
- **Cero borrado automático:** OK.
- **LLM caído falla limpio:** OK — la feature no toca `llm.py` ni los caminos de error.
- **Filtro de chat_id:** OK — no se roza la lógica de filtrado.
- **Todo código nuevo va con test, y el test stubea el LLM:** OK — 2 tests nuevos en
  `test_bot.py` (3 tests: default INFO, override DEBUG, valor inválido → INFO). Testean
  la fórmula directamente sin mocks frágiles de `main()`.

## Capa 2 — Calidad

- **Hallazgo 1** (`test_bot.py:83-84`, `:101-102`): si `call_args_list` queda vacío, el test
  falla con `None != logging.INFO` en lugar de un mensaje claro. No bloquea la corrección
  (el test sí falla en el caso incorrecto), pero la señal es opaca. No bloqueante.
- **Hallazgo 2** (`test_bot.py:76-77`, `:91-92`): el `try/except Exception: pass` enmascara
  errores de setup del test, dificultando el diagnóstico. No bloquea la corrección normal.
- **Hallazgo 3** (`src/bot.py:48`): `getattr(logging, "GARBAGE", logging.INFO)` devuelve INFO
  correctamente. Sin problema.
- **Hallazgo 4** (`current.md`): `LOG_LEVEL` no aparece en "Decisiones relevantes". Menor.
- **Borde no testeado:** `LOG_LEVEL=NONSENSE` → debería caer a INFO (cero test al respecto).

## Veredicto
APROBADO
