# Review — reviewer + reconciliación de harness

> Auditoría en frío del `git diff --staged`. La feature NO es código de bot: añade
> `.claude/agents/reviewer.md` y reescribe secciones de `AGENTS.md` y `CLAUDE.md` para
> introducir un subagente `reviewer` obligatorio en el cierre de sesión.

## Capa 1 — Invariantes
Los invariantes duros (borrado sin confirmación, cero borrado automático, LLM caído falla
limpio, filtro de chat_id, test que stubea el LLM) son invariantes de **código del bot**.
El diff staged no toca `src/` ni `tests/` — son solo ficheros de harness en Markdown. Por
tanto la Capa 1 **no aplica** a esta feature; no la fuerzo. Como nota positiva, el cambio
*refuerza* estos invariantes en vez de tocarlos: `reviewer.md:24-35` los reproduce
fielmente y los declara bloqueantes para futuros diffs.

- Borrado/edición sin confirmación: N/A (no hay código en el diff).
- Cero borrado automático: N/A.
- LLM caído falla limpio: N/A.
- Filtro de chat_id: N/A.
- Test nuevo que stubea el LLM: N/A.

## Capa 2 — Calidad

Coherencia interna del cambio de harness (que es lo que sí aplica):

- **Coherencia AGENTS.md ↔ CLAUDE.md: OK.** Ambos convergen en el mismo modelo: un único
  agente para implementar + reviewer obligatorio en el cierre + resto de subagentes
  diferido a tripwires. `CLAUDE.md:49-58` y `AGENTS.md:48-71` no se contradicen entre sí ni
  consigo mismos. La línea vieja de CLAUDE.md ("No uses la estructura líder/implementador/
  revisor todavía") quedó sustituida sin residuos contradictorios.

- **Orden del §4 de AGENTS.md: correcto.** El paso 5 (`AGENTS.md:42-46`) ordena stagear
  TODO —incluidos los `progress/*` recién tocados— *antes* de lanzar el reviewer, que audita
  `git diff --staged`. Es el orden necesario: la Capa 2 del reviewer exige verificar que
  `current.md` no quedó vacío/desactualizado, y eso solo es visible si `progress/*` está en
  el stage. Verificado en la práctica: en este mismo review `current.md` aparece coherente
  (no vacío, refleja Fase 3 completa, 142 tests verdes) — la mecánica funciona.

- **Consistencia de nombres del artefacto: OK.** `reviewer.md:19` y `:65` escriben en
  `progress/review_<feature>.md`; `AGENTS.md:70-71` referencia el mismo patrón. Sin deriva.

- **HALLAZGO (no bloqueante) — `reviewer.md:4`:** el frontmatter declara
  `tools: Bash, Read, Grep, Glob`, una allowlist cerrada que **omite `Write`/`Edit`**. Pero
  el propio agente tiene como paso final obligatorio *escribir* `progress/review_<feature>.md`
  (`reviewer.md:19`, `:65-83`, y refrendado en `AGENTS.md:43-44`). Bajo la lectura canónica
  de `tools:` como restricción dura, el reviewer no podría emitir su dictamen y la "puerta
  dura" del cierre quedaría inejecutable. No bloqueo porque (a) el lanzador puede conceder
  herramientas al invocar y de hecho este review se ha podido escribir, así que no puedo
  *probar* que el runtime deniegue la escritura; y (b) es trivial de corregir. Recomendación:
  añadir `Write` (o `Edit`) a la línea 4 para que el frontmatter sea autoconsistente con las
  instrucciones del propio fichero.

- **Higiene de cierre: OK.** El stage contiene exactamente los 3 ficheros de la feature
  (`git diff --staged --name-status`). El `_commit_msg.tmp` modificado en working tree **no**
  está staged (ya ignorado en commit a0f3034), así que no se cuela en el commit. Sin TODOs
  sin contexto ni restos de debug en el Markdown.

## Veredicto
APROBADO
