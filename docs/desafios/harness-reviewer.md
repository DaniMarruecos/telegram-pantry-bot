# Desafío: un segundo reviewer, esta vez para el harness (2026-06-16)

## El problema

El `reviewer` (`.claude/agents/reviewer.md`) audita el **código** en el cierre de sesión.
Pero el andamiaje que gobierna el proyecto —`CLAUDE.md`, `AGENTS.md`, `docs/`,
`progress/current.md`, los hooks— **nunca lo audita nadie en frío**. Lo escribe y lo retoca
la misma sesión que lo usa, así que arrastra el mismo punto ciego que motivó al reviewer de
código: el autor no ve el bloat, las contradicciones ni el drift que ha ido acumulando.

## La decisión

Un segundo subagente, `harness-reviewer`, con tres diferencias deliberadas respecto al de
código. **No son accidentes; no las "unifiques" en una futura limpieza:**

1. **Consultivo, no puerta dura.** El reviewer de código devuelve `APROBADO/BLOQUEADO` y
   bloquea el commit. El harness-reviewer devuelve hallazgos + recomendaciones priorizadas,
   sin veredicto. Razón: el harness no tiene un "verde/rojo" objetivo como los tests; su
   calidad es de criterio. Forzar un bloqueo binario sobre algo subjetivo genera o bien
   ruido-que-bloquea o bien un sello de goma. Dani lo pidió explícitamente así: "que observe
   y dé su opinión".

2. **Disparo manual, fuera del cierre automático.** El reviewer de código es obligatorio en
   cada cierre (`AGENTS.md` §4). El harness-reviewer lo lanza Dani cuando quiere, porque el
   harness no cambia en cada sesión: auditarlo en cada cierre sería ceremonia sin señal.

3. **Modelo `opus`, no `sonnet`.** El de código revisa un diff acotado contra invariantes casi
   mecánicos. El harness-reviewer juzga coherencia global y altitud de instrucciones —tarea de
   criterio, más cara, menos frecuente—; el modelo más capaz se gana su coste aquí.

Lo que **sí** comparten (y se mantiene): arranque en frío (subagente, no skill —un skill
heredaría el contexto sesgado de la sesión y perdería todo su valor), y la regla
anti-teléfono: el output vuelve como texto y **el lanzador** lo persiste en
`progress/harness_review_<fecha>.md`.

## El research (por qué estos criterios y no otros)

Las cinco dimensiones del reviewer salen de research-first (regla `AGENTS.md` §3), no de
memoria. Fuentes, todas verificadas el 2026-06-16:

- Anthropic, "Effective context engineering for AI agents" → altitud correcta, minimalismo /
  context rot, tools sin solape, divulgación progresiva.
- Anthropic, "Effective harnesses for long-running agents" → estado en disco como single
  source of truth, protocolo de arranque, loops de verificación, prevenir "hecho" prematuro.
- 12-Factor Agents (ya citado en el plan maestro) → control en código y no en el LLM para los
  invariantes duros.

Estas fuentes son las mismas que el proyecto ya cita en el plan maestro de `current.md`, así
que el reviewer juzga el harness con la misma vara con la que se diseñó: coherencia, no
doctrina importada de fuera.
