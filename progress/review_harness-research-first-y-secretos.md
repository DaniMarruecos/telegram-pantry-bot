# Review — harness-research-first-y-secretos

**Fecha:** 2026-06-11
**Diff auditado (staged):** `CLAUDE.md`, `AGENTS.md`, `docs/desafios/conocimiento-externo.md`,
`progress/current.md`, `.claude/agents/reviewer.md`.

## Qué se revisó

Cambios al harness (no toca código `.py`):
- Regla dura de **seguridad de secretos** en `CLAUDE.md` (un secreto nunca se materializa
  como valor literal; vive en `.env`/env del SO; si se filtra, rotar).
- Regla **research-first** en `AGENTS.md §3` + fila `docs/desafios/` en el mapa §2 +
  primer fichero `docs/desafios/conocimiento-externo.md`.
- Cambios previos incluidos: paso "Compacta `current.md`" en §4 (renumerado) + borrado
  del bloque "Interfaces clave" en `current.md`.

## Dictamen del reviewer (en frío)

- **Capa 1 (invariantes del bot):** sin violaciones — el diff es solo documentación de proceso.
- **Capa 2 (calidad):**
  - Regla de secretos: bien planteada y accionable, coherente con `src/bot.py` (usa
    `os.environ`) y `.env.example`. Sin huecos.
  - Regla research-first: coherente con §3, no contradice "un único agente" de `CLAUDE.md`.
  - `docs/desafios/conocimiento-externo.md`: formato consistente, sin red flags.
  - Borrado en `current.md`: no es pérdida real — las firmas borradas ya estaban
    desactualizadas respecto a `src/` (p.ej. `get_alimentos` ya no existe). Compactar mejora.
  - **Hallazgo bloqueante:** el renumerado de §4 movió el paso del reviewer del punto 5 al 6,
    pero dos referencias cruzadas seguían diciendo "punto 5": `AGENTS.md:86` y
    `.claude/agents/reviewer.md:27`. Referencia rota que despista al propio reviewer.

**Veredicto inicial:** `BLOQUEADO` (condicional: "tras ese ajuste de dos líneas, el resto
del diff está listo para commitear sin más cambios").

## Resolución

- `AGENTS.md:86`: "§4, punto 5" → "§4, punto 6". ✅ aplicado.
- `.claude/agents/reviewer.md:27`: "§4, punto 5" → "§4, punto 6". ✅ aplicado.

Ambos fixes nombrados por el reviewer están aplicados y staged. Blocker resuelto.

**Veredicto final:** `APROBADO` (blocker único cerrado; el reviewer pre-aprobó el resto).
