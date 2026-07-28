# Referentes e industria — harness / agent engineering (lane B)

Investigación de quién define la práctica de "harness engineering" hoy y qué postura
defiende, con autoría y fecha verificadas contra fuente primaria. Máximo 8 hallazgos,
rankeados por autoridad de la fuente. Año de referencia: 2026 (hoy 2026-06-30).

---

## 1. Anthropic — "Building Effective Agents" (el documento fundacional)
- **Fuente:** Erik Schluntz y Barry Zhang (Anthropic, Applied AI) — "Building Effective Agents" — 19 dic 2024 — https://www.anthropic.com/research/building-effective-agents
- **Tipo:** [POSTURA/OPINIÓN] respaldada por casos de cliente de Anthropic
- **Tesis:** Distingue *workflows* (LLMs y tools orquestados por código predefinido, predecibles) de *agents* (el LLM dirige dinámicamente su propio proceso). Recomendación explícita: "find the simplest solution possible, and only increase complexity when needed" — empezar con prompts simples, optimizar con evals, añadir sistemas agénticos multi-paso solo cuando las soluciones simples no bastan. "The most successful implementations weren't using complex frameworks... they were building with simple, composable patterns."
- **Tensión/contradicción:** Es la base que tanto Cognition (#2) como el propio Anthropic posterior (#3, multi-agent research system) citan o matizan. Cognition la respeta pero la extiende con principios de context-sharing más estrictos; el propio Anthropic la "viola" parcialmente un año después al documentar un sistema multi-agente de producción.
- **Relevancia APP-Casita:** Es la justificación directa del diseño actual del proyecto — un solo agente implementador, sin orquestación, complejidad añadida solo bajo tripwire. CLAUDE.md ya sigue este principio al pie de la letra.

## 2. Cognition (Devin) — "Don't Build Multi-Agents"
- **Fuente:** Walden Yan (Cognition) — "Don't Build Multi-Agents" — 12 jun 2025 — https://cognition.com/blog/dont-build-multi-agents
- **Tipo:** [POSTURA/OPINIÓN] con casos concretos de fallo (ejemplo "Flappy Bird")
- **Tesis:** Las arquitecturas multi-agente paralelas son frágiles en producción porque "the decision-making ends up being too dispersed and context isn't able to be shared thoroughly enough between the agents". Propone dos principios: (1) "Share context, and share full agent traces, not just individual messages"; (2) "Actions carry implicit decisions, and conflicting decisions carry bad results". Recomienda agentes single-threaded lineales; para tareas que exceden la ventana de contexto, usar un compresor de historial basado en LLM en vez de fragmentar en subagentes paralelos.
- **Tensión/contradicción:** Choca directamente con el propio engineering blog de Anthropic sobre su sistema de investigación multi-agente (#3), publicado un día después de este post — la industria lo leyó explícitamente como una réplica cruzada. Acuñó el término "context engineering" que luego Anthropic adoptó y formalizó en su propio post (#4). Nota de vigencia: según cobertura posterior, Cognition ha matizado su postura original y ha dado a Devin un servidor MCP para invocar otras instancias de Devin — la postura "nunca multi-agente" se ha suavizado con el tiempo.
- **Relevancia APP-Casita:** Valida directamente la decisión ya tomada en CLAUDE.md de "un único agente para implementar" con el reviewer como única excepción — el riesgo que describe Yan (decisiones implícitas divergentes entre agentes paralelos) es exactamente lo que el harness actual evita al no montar estructura líder/implementador.

## 3. Anthropic — "How we built our multi-agent research system"
- **Fuente:** Anthropic Engineering — "How we built our multi-agent research system" — jun 2025 — https://www.anthropic.com/engineering/multi-agent-research-system
- **Tipo:** [PRÁCTICA DOCUMENTADA] — sistema real en producción (Claude Research)
- **Tesis:** Arquitectura orquestador-trabajador: un lead agent (Opus) coordina y delega en subagentes (Sonnet) que exploran en paralelo. Reportan 90.2% de mejora frente a un único Opus en tareas de investigación amplia, y que "token usage by itself explains 80% of the variance" en el rendimiento. Contrato explícito por subagente: objetivo, formato de salida, qué herramientas/fuentes usar, límites claros de la tarea — el prompt engineering fue la palanca principal. Coste: ~15x los tokens de una interacción de chat normal; solo se justifica en tareas de alto valor.
- **Tensión/contradicción:** Es la contraparte directa de Cognition (#2): Anthropic sí recomienda multi-agente, pero **solo** para tareas ampliamente paralelizables sin dependencias secuenciales entre subagentes (investigación abierta), no para construir código de forma coordinada — ahí el propio Anthropic en su doc de subagentes de Claude Code (#5) da una guía mucho más cercana a Cognition.
- **Relevancia APP-Casita:** Baja directa pero relevante como contraste — confirma que multi-agente solo paga cuando hay paralelismo real sin dependencias y el coste 15x se justifica por el valor de la tarea; un bot de Telegram de una familia de 2 personas no cumple ese perfil, así que refuerza la decisión de NO escalar.

## 4. Anthropic — "Effective context engineering for AI agents"
- **Fuente:** Prithvi Rajasekaran, Ethan Dixon, Carly Ryan, Jeremy Hadfield (Applied AI team, Anthropic) — "Effective context engineering for AI agents" — 29 sep 2025 — https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents
- **Tipo:** [POSTURA/OPINIÓN] con guía operativa concreta
- **Tesis:** El contexto es un recurso finito con retornos decrecientes ("context rot": a más tokens, peor recall, por la relación n² de atención). El system prompt debe estar a la "altitud correcta": ni hardcoded ni vago, "specific enough to guide behavior effectively, yet flexible enough". Recomienda carga *just-in-time* (mantener identificadores ligeros — rutas de archivo, queries guardadas — y cargar bajo demanda) sobre pre-cargar todo. Para sesiones largas: compactación (resumir y reiniciar ventana) o note-taking estructurado (archivos NOTES.md externos) como "memoria persistente con overhead mínimo".
- **Tensión/contradicción:** Formaliza y nombra (oficialmente, desde Anthropic) el término "context engineering" que Cognition había acuñado/popularizado tres meses antes — ambos convergen en que gestionar el contexto importa más que el prompt en sí, aunque Cognition lo aplica para argumentar contra multi-agente y Anthropic lo aplica para *diseñar* subagentes con contexto aislado.
- **Relevancia APP-Casita:** Esto es, literalmente, lo que `progress/current.md` + `AGENTS.md` + CLAUDE.md ya implementan: estado en disco en vez de en el chat, mapa de "qué leer y cuándo" en vez de cargar todo, y un reviewer que arranca en frío con contexto aislado. El patrón NOTES.md externo que describen es exactamente el rol que cumple `progress/current.md`.

## 5. Anthropic — "How and when to use subagents in Claude Code"
- **Fuente:** Claude (Anthropic) blog — "How and when to use subagents in Claude Code" — 7 abr 2026 — https://claude.com/blog/subagents-in-claude-code
- **Tipo:** [PRÁCTICA DOCUMENTADA] — guía oficial del producto que usa este propio harness
- **Tesis:** Usar subagentes cuando: la investigación requiere leer "diez o más archivos", hay "tres o más piezas de trabajo independientes" sin dependencias entre sí, o se necesita una verificación sin que el historial de conversación sesgue el análisis. Evitar subagentes cuando hay dependencia secuencial estricta ("step two needs the full output of step one") o dos agentes editarían el mismo archivo en paralelo — "a recipe for conflict". Los subagentes devuelven solo un resumen condensado, no su contexto bruto.
- **Tensión/contradicción:** Reconcilia #2 y #3: confirma el criterio de Cognition (no fragmentar trabajo secuencial dependiente) pero dentro del propio framework de subagentes de Anthropic. Es la fuente más directamente accionable porque describe la misma herramienta (Claude Code) que usa este proyecto.
- **Relevancia APP-Casita:** Es el criterio técnico exacto que ya cita CLAUDE.md para el subagente `reviewer` (verificación sin que el historial de implementación sesgue el análisis) y para NO escalar a más subagentes (las tareas de este bot son mayormente secuenciales y dependientes, no paralelizables en 10+ archivos independientes).

## 6. Andrej Karpathy — "Agentic engineering" (Sequoia AI Ascent 2026)
- **Fuente:** Andrej Karpathy — fireside chat, Sequoia AI Ascent 2026, resumen propio — "Sequoia Ascent 2026 summary" — jun 2026 — https://karpathy.bearblog.dev/sequoia-ascent-2026/
- **Tipo:** [POSTURA/OPINIÓN] de un referente individual (ex-Tesla AI, ex-OpenAI, sin afiliación de lab activa)
- **Tesis:** Distingue "vibe coding" (sube el suelo, accesible a cualquiera) de "agentic engineering" (sube el techo): "the professional discipline of coordinating fallible agents while preserving correctness, security, taste, and maintainability". El ingeniero agéntico no acepta código generado a ciegas: diseña specs, supervisa planes, inspecciona diffs, escribe tests, crea loops de evaluación, gestiona permisos, aísla worktrees. Marco más amplio "Software 3.0": el contexto window es la nueva RAM, los pesos del modelo son la nueva CPU, prompting es programar.
- **Tensión/contradicción:** No contradice a Anthropic/Cognition en lo técnico, pero pone el énfasis en la disciplina humana de supervisión (specs, evals, permisos) más que en la arquitectura del agente en sí — un eje distinto (proceso vs. estructura) que complementa, no compite con, los hallazgos #1-5.
- **Relevancia APP-Casita:** Justifica directamente piezas del harness que no son "arquitectura de agente" sino disciplina de proceso: el hook de lint+test obligatorio, el protocolo de escritura en `progress/current.md` "mientras trabajas, no al final", y los invariantes duros de `tecnico.md` — son exactamente el tipo de "diseño de specs + permission design + evaluation loops" que Karpathy describe como el verdadero trabajo del ingeniero agéntico.

## 7. Anthropic — "Equipping agents for the real world with Agent Skills"
- **Fuente:** Anthropic Engineering — "Equipping agents for the real world with Agent Skills" — 16 oct 2025 (actualizado 18 dic 2025 con estándar abierto cross-platform) — https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills
- **Tipo:** [PRÁCTICA DOCUMENTADA] — feature de producto con razonamiento de diseño publicado
- **Tesis:** Las Skills son carpetas con instrucciones/scripts/recursos que el agente carga *dinámicamente* solo cuando son relevantes, en vez de inflar el system prompt o el contexto permanente. Es la aplicación concreta de "just-in-time context loading" (ver #4) al nivel de producto: en vez de un único CLAUDE.md monolítico, conocimiento modular cargado bajo demanda.
- **Tensión/contradicción:** Ninguna — es coherente y consistente con #4; de hecho es su implementación productizada.
- **Relevancia APP-Casita:** Relevante como posible evolución futura: si `AGENTS.md` empieza a acumular demasiados "mapas de cuándo leer qué", convertir secciones en Skills cargadas bajo demanda sería el siguiente paso natural — pero hoy, con un codebase que "cabe en contexto" (CLAUDE.md dixit), añadir Skills sería complejidad prematura según el propio principio #1.

## 8. OpenAI Agents SDK — guía de orquestación y handoffs
- **Fuente:** OpenAI — "Orchestration and handoffs" / "Agent orchestration", OpenAI Agents SDK docs — vigente 2026 — https://openai.github.io/openai-agents-python/multi_agent/ y https://developers.openai.com/api/docs/guides/agents/orchestration
- **Tipo:** [PRÁCTICA DOCUMENTADA] — guía oficial de un SDK de producción competidor
- **Tesis:** Dos patrones: "Manager" (un orquestador central invoca subagentes como tools y retiene el control) y "Handoffs" (un agente entrega el control completo a un especialista). Principio de diseño explícito: "Start with one agent whenever you can, adding specialists only when they materially improve capability isolation, policy isolation, prompt clarity, or trace legibility" — partir en agentes demasiado pronto crea más prompts, trazas y superficies de aprobación sin necesariamente mejorar el flujo.
- **Tensión/contradicción:** Converge con Anthropic (#1) y Cognition (#2) pese a venir de un competidor directo — el consenso cruza labs: "empieza con uno, añade especialistas solo si se gana algo medible" es prácticamente idéntico en los tres.
- **Relevancia APP-Casita:** Tercer punto de datos independiente (no-Anthropic) que confirma que la arquitectura actual del proyecto (un agente, reviewer diferido a un tripwire) no es una limitación provisional sino la práctica recomendada por toda la industria mientras la complejidad real no lo exija.

---

## Mapa de consenso vs disputa

**Consenso amplio (cruza Anthropic, Cognition y OpenAI):** empezar siempre con el sistema más simple posible — un agente, un hilo — y solo añadir subagentes/orquestación cuando hay una señal medible (paralelismo real sin dependencias, aislamiento de contexto necesario, o trabajo que satura una sola ventana). Los tres labs coinciden, además, en que "context engineering" — qué información entra en la ventana y cuándo — importa hoy más que el prompt en sí.

**Disputa real:** el desacuerdo entre Cognition y el propio Anthropic no es "multi-agente sí/no" en abstracto, sino **para qué tipo de tarea**. Cognition habla de tareas con dependencias secuenciales fuertes (construir software coherente) donde el multi-agente paralelo rompe por decisiones implícitas divergentes; Anthropic defiende multi-agente para investigación ampliamente paralelizable sin dependencias cruzadas (su propio sistema de Research). La guía de subagentes de Claude Code (#5) termina dándole la razón a Cognition en el caso que más se parece a "escribir código": evita subagentes paralelos cuando hay dependencia secuencial o edición del mismo archivo. Karpathy aporta un eje ortogonal — pone el foco en la disciplina humana de supervisión (specs, evals, permisos) en vez de en la topología del agente, sin tomar partido en la disputa técnica.

**Para APP-Casita:** el harness actual (un agente implementador, reviewer único diferido a tripwire, estado vivo en `progress/current.md`, mapa de lectura en `AGENTS.md`) está alineado con el consenso de los ocho referentes, no es una versión "incompleta" a la espera de madurar — es la práctica recomendada para el perfil de tarea (secuencial, dependiente, codebase que cabe en contexto) que tiene este proyecto.
