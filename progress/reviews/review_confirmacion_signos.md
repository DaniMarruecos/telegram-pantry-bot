# Review — fix `_es_confirmacion` (signos de puntuación) + plan maestro sesión 4

**Fecha:** 2026-06-12 · **Reviewer:** subagente en frío sobre `git diff --staged`

## Capa 1 — Invariantes

- Borrado/edición sin confirmación: OK. El cambio solo amplía qué *string* cuenta como
  confirmación (tras strip de puntuación), no toca el flujo de control. `continuar_quitar`
  sigue exigiendo `_es_confirmacion(mensaje)` antes de cualquier `db.eliminar_*`.
- Cero borrado automático: OK. Ningún `DELETE`/`eliminar_*` nuevo en el diff.
- LLM caído falla limpio: OK. No tocado.
- Filtro de chat_id: OK. No tocado.
- Todo código nuevo con test, LLM stubbeado: OK. 21 casos parametrizados nuevos.
  172/172 tests verdes.

## Capa 2 — Calidad

- **Correctness del strip** verificado con ejecución real: `"¡Sí!"` → acepta;
  `"¡No!"` → rechaza (sin colisión con `CONFIRMACIONES`); `"!!!"`/`""`/`"   "` →
  rechazan; `"sí pero mañana"` → rechaza. Sin falsos positivos hacia confirmación en el
  camino que precede a borrados.
- **Cobertura**: acentos, mayúsculas, signos españoles, puntuación final, espacios,
  negación, ruido, vacíos. Buen balance dado que la función guarda el camino de borrado.
- **Arquitectura**: confinado a `src/handlers.py`, capa correcta, sin drift.
- **Higiene**: sin prints, TODOs ni temporales.

## Hallazgos menores (corregidos antes del commit)

1. Sección "Free App Timer" duplicada/contradictoria en `current.md` → consolidada.
2. Contador "154 verdes" desactualizado → 172.

## Veredicto

**APROBADO**
