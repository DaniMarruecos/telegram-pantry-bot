# Review — fix-bugs-post-fase3

> Dictamen del subagente `reviewer` (segunda pasada, tras un BLOQUEADO previo).
> Devuelto como texto y persistido por el lanzador (ver `AGENTS.md` §4, punto 5).

## Capa 1 — Invariantes

- **Borrado/edición sin confirmación:** OK. Los cambios en `handlers.py` solo afectan al
  valor de `fecha_mostrar` en el mensaje de respuesta, no al flujo de confirmación.
- **Cero borrado automático:** OK. No hay nuevos `DELETE`; el diff no toca `continuar_quitar`.
- **LLM caído falla limpio:** OK. El único cambio en `llm.py` es el texto del prompt dentro
  de `analizar_mensaje`; el manejo de `LLMError` no se toca. El `except LLMError` de
  `iniciar_anadir_alimento` (handlers.py:104-105) sigue intacto.
- **Filtro de chat_id:** OK. El diff no toca `bot.py`, `dispatcher.py` ni puntos de entrada.
- **Todo código nuevo va con test, y el test stubea el LLM:** OK. Se añaden 4 tests en
  `tests/test_llm.py` que cubren `analizar_mensaje`, todos con `fake_openai`. El test
  modificado de `handlers.py:161` usa `FakeClienteLLM`. Ningún test llama a la API real.

## Capa 2 — Calidad

- **Bug 1 — aritmética de fecha (`handlers.py:78-83`):** correcta. (2026-08-15 − 2026-06-01)
  = 75 días; ceil(75/30) = 3; sumar_meses(2026-06-01, 3) = 2026-09-01. Lo mostrado coincide
  con lo que el sistema recalcula en consultas. Test `test_handlers.py:161` lo verifica.
- **Efecto secundario reconocido:** la fecha mostrada puede diferir de la literal del usuario.
  El diff elige consistencia sobre literalidad — decisión correcta dada la arquitectura (la BD
  no almacena caducidad explícita). Punto de diseño aceptable dentro del alcance del fix.
- **Bug 2 — prompt de `analizar_mensaje` (`llm.py:132-138`):** cambio mínimo y correcto; añade
  normalización solo para `consultar_medicamento`, mantiene el resto. La normalización
  semántica depende del LLM y no es testeable de forma determinista (documentado en
  `history.md`). Los 4 tests cubren lo testable: normalización de intención desconocida a
  `no_entendido` y conversión de entidad vacía/null a `None`.
- **`LLMError` en `analizar_mensaje`:** cubierto genéricamente por los tests de bajo nivel de
  `_completar_json` (`test_api_caida_*`, `test_respuesta_no_json_*`, `test_respuesta_vacia_*`).
  No es un hueco que justifique bloqueo.
- **`_commit_msg.tmp` eliminado del stage:** temporal rastreado por error; su eliminación es
  limpieza correcta, sin riesgo.
- **`progress/current.md` y `history.md`:** coherentes. `current.md` no se vacía, elimina la
  sección "Bugs conocidos" (resueltos) y actualiza el contador a 146. `history.md` documenta
  ambos fixes.

## Veredicto
APROBADO
