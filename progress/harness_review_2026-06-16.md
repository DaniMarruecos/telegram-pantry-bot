# Harness review — 2026-06-16

> Informe del subagente `harness-reviewer` en su estreno. Persistido por el lanzador (regla
> anti-teléfono, `AGENTS.md §5`). Incluye el test de calibración (¿hace overfitting?) y el bucle
> find→fix→confirm de esta sesión.

## Contexto: por qué este informe existe

Se montó el subagente `harness-reviewer` y, antes de fiarse de él, se sometió a un test
explícito: un auditor de objetivo abierto (el harness no tiene "verde/rojo" como los tests)
corre el riesgo de **overfitting** — rellenar checklist, sobreajustarse a la fuente que se le
dio, o sesgo de autojustificación (encontrar problemas para parecer útil). Se lanzó dos veces:
una sobre el harness original (smoke test) y otra sobre el harness ya saneado (confirmación).

## Veredicto del test de calibración: NO hace overfitting

Evidencia conductual, no impresión:

- **No rellenó checklist.** Dejó dimensiones enteras (verificación, subagentes) con "Sin
  hallazgos" y las elogió, en vez de fabricar un hallazgo por casilla.
- **No se sobreajustó a la fuente.** No juzgó "Anthropic dice X, no lo cumples"; juzgó contra
  las **propias reglas del proyecto** ("`current.md` viola su propio mandato de compactación",
  "`tecnico.md` manda pero está obsoleto"). Esa es la propiedad clave que lo hace fiable.
- **Se autodelató.** En el primer run cazó un bug en su **propia** spec (puntero `§4.4`
  inexistente → `§4, punto 4`). Un auditor sesgado a validarse no hace eso.
- **No alucinó.** Su hallazgo estrella (`tecnico.md` desactualizado) se verificó contra el
  código (`llm.py:25`, `db.py:38-48`) antes de actuar: era real.
- **Triaje honesto.** Los nits (línea duplicada, micro-puntero de `CLAUDE.md`) los marcó como
  menores y los difirió, sin inflarlos.

Límite reconocido: son dos muestras, no una garantía estadística. La razón **estructural** de
que no sobreajuste es que su prompt lo ancla a las reglas del propio proyecto, no a doctrina
externa. Si un run futuro lo ve inflar hallazgos, el ajuste es endurecer esa ancla.

## Hallazgos y resolución (bucle find→fix→confirm)

Los hallazgos sustantivos se actuaron en esta misma sesión:

| Hallazgo | Verificado en | Acción |
|---|---|---|
| `tecnico.md` (doc que "manda") con modelo y esquema obsoletos | `llm.py:25`, `db.py:38-48` | Reconciliado: `gpt-5.4-mini` + Responses API; `ubicacion`/`fecha_entrada`/`fecha_caducidad` |
| `current.md` ~343 líneas, viola su mandato de compactación | `AGENTS.md §4` pto 4 | Compactado a ~120; tabla src/ y duplicados fuera; histórico a `history.md` |
| Triple estado contradictorio de `DB_PATH` | 3 secciones de `current.md` | Consolidado en una línea (resuelto 2026-06-15) |
| Encabezado "Frigo MVP Completado" contradice el cuerpo | `current.md` | Reescrito |
| Nota `pre-push` (`core.hooksPath`) solo en `current.md` (efímero) | — | Movida a `docs/conventions.md` |
| **(2º run) Sección frigo presentaba como "pendiente" algo ya implementado** | `scheduler.py:39-48` | Reescrita: alerta básica VIVA (`<=2`, mensaje único) + refinamiento pendiente |
| **(2º run) Backlog ítem 5: despensa "no está en presentación" impreciso** | `presentacion.py:33` | Acotado: `_nombre_lugar` ya la mapea; solo `linea_alimento` falta |
| **(2º run) `CLAUDE.md` dice que el hook "corre los tests"** | `scripts/run_tests.py` | Corregido a "lint (ruff) + tests" |

El hallazgo del 2º run (sección frigo) es el más instructivo: era un **punto ciego del autor**
—al compactar `current.md` se copió el encabezado "pendiente de implementar" sin verificar que
una versión básica ya vivía en `scheduler.py`—. Exactamente el tipo de error que un revisor en
frío caza y el autor no. Validó el valor del subagente en su propio estreno.

## Diferido (no para hoy)

- Cuando se implemente la nota de voz (Whisper), retirar "voz" de `producto.md` §Fuera de
  alcance, para no dejar un puntero rancio.

---

# Harness review — 2026-06-16 (2ª auditoría, tarde)

> Disparada por Dani tras observar acumulación de `review_*.md` en `progress/`. Persistido por
> el lanzador (`AGENTS.md §5`).

## Pregunta concreta de Dani
1. ¿`history.md` append-only contamina contexto? **No.** Lectura perezosa, protegido por
   `AGENTS.md §2/§6`; a 469 líneas está bajo el umbral de archivado (~600). Coste: disco, no tokens.
2. ¿Los `review_*.md` acumulados son problema? **No de contexto, sí de claridad.** No entran
   en arranque. Pero sin política de retiro crecen indefinidamente y entierran `current.md`/
   `history.md` en un `ls progress/`.
3. ¿Algo más? Drift de cifras (209 vs 230 tests en `current.md`) y re-hinchado de `current.md`
   con detalle inferible del código.

## Hallazgos y acciones tomadas en sesión

| Hallazgo | Acción |
|---|---|
| `current.md`: "209 tests" (debería ser 230) | Corregido a 230 |
| `current.md`: `harness-reviewer` marcado como "nuevo 2026-06-16" (caduca) | Quitado "nuevo" |
| `current.md`: sección "Backlog frigo resuelto" duplica `history.md` | Eliminada |
| `current.md`: "Frigo alertas VIVAS" cita firmas concretas inferibles del código | Colapsado a 3 líneas de estado |
| `current.md`: esquema/modelo duplica `tecnico.md` | Sustituido por puntero |
| 14 `review_*.md` en raíz de `progress/` sin política de retiro | Movidos a `progress/reviews/`; política añadida en `AGENTS.md §6` |
| `AGENTS.md §4` apuntaba a `progress/review_<feature>.md` | Actualizado a `progress/reviews/review_<feature>.md` |

## Diferido

- Nit del hook `run_tests.py`: `except` silencioso cuando falta el venv. Actuar cuando se
  toque `run_tests.py` por otra razón.
- Acción pendiente de Dani (sin cambio): añadir `PORT=8080` en panel JustRunMy.App + redeploy.
