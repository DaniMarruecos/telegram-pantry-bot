# Síntesis — Investigación de harness engineering (2026-06-30)

> Fusión de los tres lanes (A empírico, B referentes, C mecanismos). Quita duplicados,
> resuelve contradicciones, y baja todo a decisiones para APP-Casita. Los ficheros fuente
> (`A-empirico.md`, `B-referentes.md`, `C-mecanismos.md`) tienen el detalle por hallazgo.
> **Citas verificadas a mano por el lanzador:** el paper de Microsoft (`arXiv:2606.10209`,
> subido 8-jun-2026) y el artículo de Anthropic "Effective harnesses for long-running agents"
> existen y dicen lo que los agentes reportan. El resto se reporta con su fuente sin re-verificar.

## 1. La tesis central (donde convergen los tres lanes)

**El contexto es un recurso finito y degradable; el trabajo del harness es administrarlo, no
llenarlo.** Esto no es opinión: está medido.

- **Degradación real y temprana** (A#1, Chroma "Context Rot", jul-2025): 18 modelos frontera
  pierden precisión de forma no uniforme ya ~50K tokens en ventanas de 200K+. Contraintuitivo
  y medido: texto coherente dispersa MÁS la atención que texto desordenado.
- **Posición importa** (A#3, "Lost in the Middle", TACL 2024): la info en el centro del
  contexto se infrapondera. Base histórica sólida, ya matizada por trabajo reciente (mitigable,
  no ley física) — pero la dirección se sostiene.
- **Menos contexto rinde más, con cifras de extremo a extremo** (A#2, Microsoft "Less Context,
  Better Agents", jun-2026): poda + resumen automatizado = **91.6% completitud vs 71.0%** con
  historial completo, **−63% tokens**. Dominio único (50 tareas de gastos), pero es de los
  pocos papers con completitud+coste+tiempo, no solo accuracy sintética.

→ **Para APP-Casita:** esto es la justificación medida de lo que el harness ya hace —
`AGENTS.md` como mapa "lee solo lo que necesites cuando lo necesites" + `current.md` como
resumen vivo en lugar de volcar repo+historial cada sesión. No es estética: es lo que la
evidencia favorece.

## 2. El consenso de industria (B) — y por qué valida NO escalar

Tres labs, independientes, dicen lo mismo: **empieza con un agente; añade estructura solo con
señal medible.**
- Anthropic, "Building Effective Agents" (Schluntz & Zhang, dic-2024): "find the simplest
  solution possible, increase complexity only when needed".
- Cognition, "Don't Build Multi-Agents" (Walden Yan, jun-2025): multi-agente paralelo es frágil
  por decisiones implícitas divergentes; acuña "context engineering".
- OpenAI Agents SDK (vigente 2026): "Start with one agent... add specialists only when they
  materially improve isolation/clarity" — punto de datos NO-Anthropic que cierra el consenso.

**La disputa real** no es "multi-agente sí/no" sino **para qué tarea**: Anthropic defiende
multi-agente para investigación *ampliamente paralelizable sin dependencias* (su Research system:
+90.2% vs Opus solo, pero ~15x tokens); Cognition lo rechaza para trabajo *secuencial dependiente*
(escribir software coherente). La guía oficial de Claude Code (B#5, abr-2026) reconcilia: subagente
cuando hay 10+ archivos o 3+ piezas independientes; un solo hilo cuando hay dependencia secuencial
o se edita el mismo archivo.

→ **Para APP-Casita:** el perfil del bot (tareas secuenciales, dependientes, codebase que cabe en
contexto) cae *exactamente* en el caso "un solo hilo". El diseño actual (implementador único +
reviewer diferido a tripwire) **no es un provisional**: es la práctica recomendada para este perfil.
Karpathy (B#6) añade el eje ortogonal que también ya cubrimos: la disciplina humana (specs, evals,
permisos, inspección de diffs) es el verdadero trabajo — y eso son los hooks de test y el protocolo
de escritura, no la topología de agentes.

## 3. Mecanismos (C) — qué ya tenemos bien, y los gaps reales

**Ya cubierto, y en algún caso por encima del estado del arte publicado:**
- **Hooks como enforcement** (C#1): la doc oficial reconoce que CLAUDE.md "is not a hard
  enforcement layer" (C#2) — para invariantes duros hay que usar hooks. APP-Casita ya lo hace
  (`run_tests.py` PostToolUse + `cierre_guard.py` Stop con exit 2).
- **Hand-off entre sesiones** (C#4, Anthropic "Effective harnesses for long-running agents"):
  el patrón canónico es `claude-progress.txt` + git history. APP-Casita lo **supera en rigor**:
  el paper deja "no marques done prematuramente" como instrucción de prompt; aquí el hook `Stop`
  lo hace cumplir en código.
- **Subagentes aislados + regla anti-teléfono-descompuesto** (C#5): `reviewer`/`harness-reviewer`
  ya alineados con la doc oficial.

**Gaps reales, ordenados por relación coste/beneficio:**

1. **`AGENTS.md` no se carga por import determinista** (C#2). Claude Code solo lee `AGENTS.md`
   porque CLAUDE.md se lo pide *en prosa*, no por `@import`. Funciona porque el modelo obedece,
   pero no hay garantía de carga. **Cambio barato:** evaluar añadir `@AGENTS.md` a CLAUDE.md para
   carga determinista. ⚠️ Verificar antes que el `@import` no arrastre el coste de cargar AGENTS.md
   *entero* siempre (rompería el propio principio de divulgación progresiva) — si el import es
   incondicional, quizá NO conviene y la prosa es deliberadamente mejor. Decisión a tomar con dato,
   no a ciegas.
2. **Frontera `current.md` vs auto memory (`MEMORY.md`) sin documentar** (C#3). Dos memorias
   conviven: `progress/current.md` (estado de *producto*, versionado en git) y auto memory (estado
   del *agente sobre el proyecto*, local, NO versionado). Riesgo: duplicar, o dejar en un fichero
   no versionado algo que debería estar en git. **Cambio barato:** una línea en AGENTS.md que fije
   qué va en cada uno.
3. **Skills y slash commands no usados** (C#6, C#8). Disponibles; APP-Casita ya practica su
   filosofía (progressive disclosure, ritual de cierre) a mano en prosa. Son **ergonomía, no
   garantía** — el hook `Stop` ya cubre el cierre de forma dura. Sin tripwire activo → diferir,
   coherente con el propio criterio del proyecto. Candidato natural si aparece un procedimiento
   multi-paso recurrente (ej. `/cierre`, o una skill "añadir tipo de alerta").

## 4. Contradicción que dejamos abierta (honesta, no resuelta)

A#2 (poda+resumen gana) vs A#4 (búsqueda en memoria cruda gana, +43% en LoCoMo, RL). Ambos con
muestras pequeñas de un solo dominio. **No está resuelto.** Lectura para el harness: por eso es
correcto mantener LAS DOS cosas — resumen vivo (`current.md`) *y* histórico crudo consultable
(`history.md` append-only, leído con grep). No elegimos un bando que la evidencia no ha cerrado.

## 5. Veredicto para APP-Casita

El harness actual está **alineado con la mejor evidencia y el consenso de industria disponibles a
jun-2026**, y en enforcement de cierre va por delante del patrón publicado por Anthropic. No es una
versión incompleta esperando madurez. Los únicos movimientos con sentido hoy son los dos gaps
baratos (#1 `@AGENTS.md` con la salvedad de verificar el coste, #2 documentar la frontera de
memorias); Skills/slash commands se quedan diferidos hasta que un tripwire los pida. Ningún paper
individual prueba que esta sea la config óptima — es la intersección razonable de dos líneas de
evidencia que aún no convergen.
