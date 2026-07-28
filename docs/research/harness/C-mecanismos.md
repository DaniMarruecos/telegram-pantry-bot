# C — Mecanismos y patrones de construcción de harness

> Lane C: building blocks concretos (skills, hooks, subagentes, MCP, gestión de contexto,
> verificación) con fuente verificable. No cubre fundamento empírico (lane A) ni
> referentes/industria (lane B). Investigado 2026-06-30.

## 1. Hooks como guardarraíles de código, no de prompt (PreToolUse/PostToolUse/Stop + exit code 2)
- **Fuente:** Claude Code Docs — "Hooks" — code.claude.com/docs/en/hooks
- **Tipo:** [PATRÓN DOCUMENTADO]
- **Qué resuelve:** Los hooks son comandos/scripts que se disparan en puntos fijos del ciclo
  de vida (`SessionStart`, `UserPromptSubmit`, `PreToolUse`, `PostToolUse`,
  `PostToolUseFailure`, `Stop`, `SessionEnd`) y se ejecutan **siempre**, "regardless of what
  Claude decides to do" (cita textual de la doc de memoria, ver hallazgo 2). Resuelven el
  problema de que las instrucciones en CLAUDE.md son contexto, no enforcement: el modelo
  puede ignorarlas; un hook no.
- **Cómo se implementa:** Se declaran en `.claude/settings.json` bajo `hooks.<Evento>`, con
  `matcher` (qué herramienta dispara el hook) y `hooks[].command`. El script recibe JSON por
  stdin y decide bloquear devolviendo **exit code 2** (bloquea y manda el motivo a stderr) o
  permitiendo con exit 0 (opcionalmente con JSON de `permissionDecision`). Tipos soportados:
  `command`, `http`, `mcp_tool`, `prompt`, `agent`.
- **Encaje APP-Casita:** Ya cubierto y es exactamente este patrón: `PostToolUse` sobre
  `Edit|Write|MultiEdit` → `scripts/run_tests.py` (lint+tests automáticos), y `Stop` →
  `scripts/cierre_guard.py` (gate de cierre que bloquea con exit 2 si hay código staged sin
  `review_*.md`/`history.md`/`current.md`). Es el ejemplo de manual de "control en código, no
  en LLM" que pide `harness-reviewer.md` §5.

## 2. CLAUDE.md es contexto, no enforcement — y sobrevive a /compact
- **Fuente:** Claude Code Docs — "How Claude remembers your project" — code.claude.com/docs/en/memory
- **Tipo:** [PATRÓN DOCUMENTADO]
- **Qué resuelve:** Aclara el límite real de CLAUDE.md: "Settings rules are enforced by the
  client regardless of what Claude decides to do. CLAUDE.md instructions shape Claude's
  behavior but are not a hard enforcement layer." Para algo que deba cumplirse siempre, la
  doc remite explícitamente a hooks. También documenta que tras `/compact`, **solo el
  CLAUDE.md de la raíz del proyecto se re-inyecta automáticamente**; los CLAUDE.md anidados
  en subcarpetas no, hasta que Claude vuelva a leer un fichero de esa subcarpeta.
- **Cómo se implementa:** Jerarquía de carga (orden: managed policy → user `~/.claude/CLAUDE.md`
  → project `./CLAUDE.md` → `CLAUDE.local.md`), tamaño recomendado <200 líneas (por adherencia,
  no por límite duro), imports con `@path` (máx. 4 saltos de recursión), y `AGENTS.md` se
  soporta vía import (`@AGENTS.md`) si se quiere compatibilidad cross-tool — Claude Code en sí
  solo lee `CLAUDE.md` de forma nativa.
- **Encaje APP-Casita:** Parcialmente cubierto con matiz importante. El proyecto usa
  `AGENTS.md` como mapa de navegación y CLAUDE.md como ley — pero Claude Code **no lee
  AGENTS.md de forma nativa**, solo lo hace porque CLAUDE.md le indica explícitamente
  leerlo como protocolo de arranque (instrucción en prosa, no import `@`). Funciona porque el
  modelo sigue la instrucción, pero no tiene la garantía de carga automática que tendría un
  `@AGENTS.md` import. Cambio de bajo coste a evaluar: añadir `@AGENTS.md` al CLAUDE.md para
  que cargue de forma determinista en vez de depender de que el modelo "decida" leerlo.

## 3. Auto memory: notas persistentes que el propio Claude escribe entre sesiones
- **Fuente:** Claude Code Docs — "How Claude remembers your project" §Auto memory — code.claude.com/docs/en/memory
- **Tipo:** [PATRÓN DOCUMENTADO]
- **Qué resuelve:** Complementa CLAUDE.md (que escribe el humano) con memoria que **escribe
  el propio Claude** a partir de correcciones del usuario, sin que nadie la mantenga a mano.
  Vive fuera de la ventana de contexto y se recupera "just in time".
- **Cómo se implementa:** Carpeta `~/.claude/projects/<project>/memory/` (una por repo git,
  compartida entre worktrees) con `MEMORY.md` como índice — se cargan **solo los primeros 200
  líneas / 25KB** al arrancar sesión — y ficheros de tema (`debugging.md`, etc.) que se leen
  bajo demanda, no al arrancar. Se activa/desactiva con `autoMemoryEnabled` en settings.json.
- **Encaje APP-Casita:** Ya está activo y en uso — es justo el fichero
  `~/.claude/projects/<proyecto>/memory/MEMORY.md` que
  aparece en el contexto de esta sesión, con notas tipo "app-casita-harness",
  "unbiased-audits", etc. Es un mecanismo nativo *aparte* de `progress/current.md` (que es
  estado del *proyecto*, versionado en git) — auto memory es estado del *agente sobre el
  proyecto*, local a la máquina, no versionado. Vale la pena que el harness documente
  explícitamente esta distinción (qué va en `current.md` vs qué se deja a auto memory) para
  no duplicar.

## 4. claude-progress.txt + git history como protocolo de hand-off entre sesiones largas
- **Fuente:** Anthropic Engineering — "Effective harnesses for long-running agents" — anthropic.com/engineering/effective-harnesses-for-long-running-agents
- **Tipo:** [PATRÓN DOCUMENTADO]
- **Qué resuelve:** El problema central de agentes que trabajan en sesiones discretas: "each
  new session begins with no memory of what came before." La solución no es un solo
  mecanismo sino dos que se refuerzan: "The key insight here was finding a way for agents to
  quickly understand the state of work when starting with a fresh context window, which is
  accomplished with the claude-progress.txt file **alongside** the git history" — el fichero
  de progreso da la narrativa legible ("qué se decidió y por qué"), git da la verdad de campo
  ("qué cambió realmente"), y cada sesión nueva arranca leyendo ambos para no fiarse solo de
  lo que el progress-file *dice* que pasó.
- **Cómo se implementa:** Arquitectura de dos agentes: un **initializer agent** (primera
  sesión) que monta `init.sh`, crea `claude-progress.txt` y hace el commit inicial; y un
  **coding agent** (sesiones siguientes) instruido a dejar el entorno limpio y el progreso
  documentado al cerrar. Incluye un gate de verificación explícito contra el problema de
  "Claude marks features as done prematurely": features se inicializan como `"failing"` en
  un JSON estructurado y solo pasan a `"passing"` tras testeo cuidadoso ("Self-verify all
  features. Only mark features as 'passing' after careful testing").
- **Encaje APP-Casita:** Ya cubierto, y de forma más estricta. `progress/current.md` +
  `progress/history.md` + git cumplen el mismo rol que `claude-progress.txt` + git history.
  La diferencia es que APP-Casita añade un control que el paper de Anthropic no impone por
  software (solo por instrucción): el hook `Stop` (`cierre_guard.py`) hace **cumplir en
  código** que el cierre no ocurra sin progress actualizado y reviewer en disco, mientras que
  el paper de Anthropic deja el "no marques done prematuramente" como instrucción de prompt.
  Es un patrón ya superado en rigor por el proyecto, no un gap.

## 5. Subagentes: aislamiento de contexto + devolución de resumen condensado
- **Fuente:** Claude Code Docs — "Create custom subagents" — code.claude.com/docs/en/sub-agents
- **Tipo:** [PATRÓN DOCUMENTADO]
- **Qué resuelve:** Evita que tareas ruidosas (exploración, logs, lectura de muchos ficheros)
  inflen el contexto principal. "Use one when a side task would flood your main conversation
  with search results, logs, or file contents you won't reference again: the subagent does
  that work in its own context and returns only the summary." Cada subagente corre en su
  propia ventana de contexto, con su propio system prompt y permisos de herramientas — y
  **arranca en frío**, sin ver la conversación previa (excepto el caso especial "fork", que sí
  hereda todo el historial pero mantiene sus tool-calls fuera del contexto del padre).
- **Cómo se implementa:** Fichero markdown en `.claude/agents/<nombre>.md` con frontmatter
  YAML (`name`, `description`, `tools`, `model`). Claude decide delegar comparando la tarea
  contra la `description` del subagente (invocación automática); también se puede invocar
  explícitamente. El runtime del subagente le impide escribir ficheros de informe en algunos
  contextos — solo devuelve texto a quien lo lanzó.
- **Encaje APP-Casita:** Ya cubierto, con diseño deliberadamente minimalista y coherente con
  la doc oficial. `reviewer` y `harness-reviewer` están definidos exactamente así (frontmatter
  con `tools`/`model`, arrancan en frío) y AGENTS.md §5 ya documenta la regla "anti-teléfono
  descompuesto" (el lanzador persiste en disco el texto que el subagente devuelve) que es
  precisamente la limitación de runtime que la doc oficial confirma.

## 6. Agent Skills: progressive disclosure de tres niveles
- **Fuente:** Claude Platform Docs — "Agent Skills" — platform.claude.com/docs/en/agents-and-tools/agent-skills/overview
- **Tipo:** [PATRÓN DOCUMENTADO]
- **Qué resuelve:** Permite instalar muchas capacidades especializadas sin penalizar el
  contexto de arranque. Tres niveles de carga: (1) metadata YAML (`name`+`description`,
  ~100 tokens) siempre cargada en el system prompt; (2) cuerpo de `SKILL.md` (<5k tokens)
  cargado solo cuando la tarea dispara la skill; (3) ficheros adicionales/scripts, leídos solo
  si se referencian, con coste de contexto prácticamente nulo porque los scripts se
  **ejecutan** vía bash y solo su output entra en contexto, nunca el código del script.
- **Cómo se implementa:** Directorio con `SKILL.md` (frontmatter `name`/`description`
  obligatorios, límites de longitud y caracteres) + ficheros de apoyo opcionales
  (`FORMS.md`, `scripts/*.py`). En Claude Code: `.claude/skills/<nombre>/SKILL.md` (personal
  en `~/.claude/skills/` o de proyecto), descubrimiento y disparo automático por Claude.
- **Encaje APP-Casita:** Nuevo / no usado todavía. El proyecto no tiene `.claude/skills/`.
  Dado que AGENTS.md ya implementa manualmente "divulgación progresiva" como instrucción en
  prosa (lee la fila del mapa que toque, no todo de golpe), una Skill sería el mecanismo
  *nativo* para encapsular un procedimiento recurrente y específico (p. ej. "cómo añadir un
  nuevo tipo de alerta de caducidad" o "cómo levantar el entorno de test con LLM stub") sin
  pagar coste de contexto hasta que se dispare. Es candidato solo si aparece un procedimiento
  multi-paso que se repite — no hay tripwire para ello todavía, coherente con el criterio de
  diferimiento que ya usa el proyecto para subagentes.

## 7. MCP: protocolo estándar para conectar el agente a sistemas externos (N×M → N+M)
- **Fuente:** Model Context Protocol — "What is the Model Context Protocol (MCP)?" — modelcontextprotocol.io/docs/getting-started/intro
- **Tipo:** [PATRÓN DOCUMENTADO]
- **Qué resuelve:** Sin protocolo común, cada combinación de aplicación-IA × herramienta
  externa exige una integración a medida (N×M integraciones). MCP estandariza cómo un cliente
  descubre tools/prompts/resources de un servidor remoto e invoca por sesión con estado, en
  vez de REST ad-hoc — reduciendo el problema a N+M integraciones (cada cliente y cada
  servidor implementan el protocolo una vez).
- **Cómo se implementa:** Servidores MCP exponen tools/resources vía JSON-RPC; el cliente
  (Claude Code) los añade con `claude mcp add` y quedan disponibles como tools normales en la
  sesión. El propio entorno de esta tarea ya tiene ejemplo concreto: el MCP `playwright`
  (control de browser/screenshots) y `justrunmyapp` (deploy/gestión de la app en producción).
- **Encaje APP-Casita:** Ya cubierto parcialmente — MEMORY.md documenta que `playwright` MCP
  está instalado globalmente (`claude mcp add --scope user playwright -- npx -y
  @playwright/mcp@latest`) y que `justrunmyapp` MCP tiene acciones bloqueadas por el
  clasificador de Claude Code (`jrnm_get_app_deploy_info_using_git`,
  `jrnm_execute_command_in_app`). No es un patrón nuevo que adoptar, es infraestructura ya
  presente; el hallazgo de valor es que la limitación conocida (acciones bloqueadas) está
  documentada en memoria, evitando que una sesión futura la redescubra a ciegas.

## 8. Slash commands: macro de prompt reutilizable, formato legado frente a Skills
- **Fuente:** Claude Code Docs (vía agregadores que citan code.claude.com) — "Slash Commands in the SDK" — code.claude.com/docs/en/agent-sdk/slash-commands
- **Tipo:** [PATRÓN DOCUMENTADO] (mecanismo confirmado; el matiz "legacy vs. recomendado" proviene de una fuente secundaria no oficial — marcar con cautela)
- **Qué resuelve:** Comandos reutilizables invocables explícitamente (`/nombre`) para flujos
  que el usuario dispara a propósito, no que Claude decide solo. Soporta `$ARGUMENTS`,
  frontmatter (`description`, `allowed-tools`) e inyección de shell (`!comando`) para traer
  datos en vivo (ej. `!git diff --cached`) al prompt.
- **Cómo se implementa:** Fichero markdown en `.claude/commands/<nombre>.md` (scope proyecto)
  o `~/.claude/commands/<nombre>.md` (scope personal); el nombre del fichero es el nombre del
  comando. Una fuente secundaria (no oficial, no verificada contra docs.claude.com) afirma que
  `.claude/commands/` es ya el formato "legacy" frente a Skills — esta afirmación específica
  **no se confirmó en la documentación oficial fetched** en esta investigación y se reporta
  con la etiqueta de cautela correspondiente.
- **Encaje APP-Casita:** Nuevo / no usado. El proyecto no tiene `.claude/commands/`. A
  diferencia de Skills (que Claude dispara solo), un slash command encaja mejor para un ritual
  que **el humano** quiere disparar a voluntad — por ejemplo, un `/cierre` que ejecute el
  checklist de AGENTS.md §4 paso a paso en vez de que el agente deba recordarlo en prosa. Es
  una mejora candidata de bajo coste, pero no urgente: el hook `Stop` ya hace cumplir el gate
  de forma dura; un slash command sería ergonomía añadida, no una garantía nueva.

## Gaps de APP-Casita

- **No usa Skills ni slash commands.** Ambos están disponibles y APP-Casita ya practica su
  filosofía (progressive disclosure, ritual de cierre) manualmente en prosa dentro de
  AGENTS.md. Son mejoras de ergonomía, no de garantía — no hay tripwire activo que las exija
  todavía, coherente con el criterio de diferimiento que el propio proyecto aplica a
  subagentes.
- **AGENTS.md no se carga por import determinista.** Depende de que el modelo siga la
  instrucción "lee AGENTS.md" en vez de un `@AGENTS.md` cargado automáticamente. Cambio
  barato, vale la pena evaluarlo.
- **Bien cubierto:** hooks como enforcement real (PostToolUse tests + Stop gate) — supera en
  rigor al propio patrón `claude-progress.txt` de Anthropic, que deja la verificación a
  instrucción de prompt. Subagentes con aislamiento de contexto y regla anti-teléfono
  descompuesto, ya alineados con la doc oficial. Estado en disco (`progress/current.md` +
  `history.md` + git) ya cumple el rol de hand-off entre sesiones largas.
- **Mecanismo nativo no explotado activamente:** auto memory (`MEMORY.md`) ya está activo de
  fondo pero el harness no documenta explícitamente la frontera entre "qué va en
  `current.md`" (estado de producto, versionado, para el equipo) y "qué se deja a auto
  memory" (aprendizajes del agente, local, no versionado) — riesgo de duplicación o de
  depender de un mecanismo no versionado para algo que debería estar en git.
