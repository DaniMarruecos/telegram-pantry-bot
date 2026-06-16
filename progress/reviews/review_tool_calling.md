# Review — Fase 2: migración llm.py a Responses API + tool calling estricto

**Fecha:** 2026-06-12 · **Reviewer:** subagente en frío sobre `git diff --staged`

## Capa 1 — Invariantes: todos OK

- Borrado solo tras `_es_confirmacion` en `continuar_quitar`; `iniciar_quitar` no escribe BD.
- `_responder` envuelve toda excepción de `responses.create` en `LLMError`; los tres
  puntos de entrada responden "sistema caído".
- `bot.py` (filtro chat_id) intacto, fuera del diff.
- 179/179 verdes en el momento del review (182 tras los fixes); cero llamadas reales.

## Capa 2 — Hallazgos (todos corregidos antes del commit)

1. **`current.md` sin actualizar** → corregido (checkboxes fase 2, tabla, contador).
2. **`ubicacion` extraído pero no consumido**: el enum evita la contaminación de
   `busqueda` (el bug original) pero `db.buscar_alimentos` no filtra por ubicación.
   → documentado honestamente en `current.md` como mejora futura, no como hecho.
3. **Regresión de defensa: cantidades negativas.** El viejo `parsear_*` clampaba
   `cantidad < 1`; el refactor lo perdió. En `iniciar_quitar` un negativo habría
   AUMENTADO stock (`cant_actual - (-2)`). → corregido: `max(1, ...)` en añadir,
   negativo→None en quitar, con tests de regresión (3 nuevos).
4. Menores no accionados: eval mide a propósito el clasificador viejo (baseline,
   anotado en el YAML); caso `datos` no-dict sin test directo (defensa sobre algo
   que strict ya garantiza).

## Veredicto

**APROBADO** (con las correcciones 1-3 aplicadas en el mismo commit).
