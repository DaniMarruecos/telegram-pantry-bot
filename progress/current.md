# Estado del proyecto

> Foto viva: qué existe y qué viene. Se actualiza al cerrar cada feature; **nunca se vacía**.
> Detalle histórico en `history.md` (append-only, léelo con `grep`). Qué hace cada módulo de
> `src/` lo responde el propio código (docstrings) + el mapa de `AGENTS.md §2`; no se duplica aquí.

## Qué hay vivo

Bot completo y desplegado: lectura (consultar) y escritura (añadir/quitar) de alimentos y
medicamentos con flujos multi-turno, alertas diarias (scheduler) y backup mensual. Soporte de
ubicación (`congelador`/`frigo`/`despensa`), con caducidad almacenada para el frigo.
**234 tests verdes** (LLM stubbeado, nunca se llama a la API real).

`anadir_alimento` soporta múltiples items en un mensaje (cola secuencial): el bot procesa el
primero (con su flujo normal, incluyendo preguntas si las necesita), y al cerrarlo arranca
automáticamente el siguiente. Si el usuario cancela, se cancela toda la cola.

Esquema de BD y modelo LLM: ver `tecnico.md` (reconciliado 2026-06-16 con el código).

## Publicado en GitHub (2026-07-28)

**https://github.com/DaniMarruecos/telegram-pantry-bot** — público, MIT. El repo local se
llama `APP-Casita`; en GitHub es `telegram-pantry-bot` (nombre autoexplicativo para CV).

- **Historial reescrito**: los 46 commits pasaron de `danimarruecospa99@gmail.com` al email
  anónimo `137060261+DaniMarruecos@users.noreply.github.com` (evita rastreo de spam). El árbol
  de ficheros se verificó idéntico antes/después. Backup del original en `refs/original/`
  (local, no empujado) — borrable con `git update-ref -d refs/original/refs/heads/master`.
- **`user.email`/`user.name` locales del repo** fijados al email anónimo: los commits nuevos
  ya no filtran el Gmail. El global sigue con el Gmail (afecta a otros proyectos).
- **Verificado antes de publicar**: escaneo de patrones de secreto sobre los 427 blobs de TODO
  el historial (0 hallazgos), `.env` nunca commiteado, 234 tests + ruff verdes, árbol en
  GitHub sin `.env`/`.venv`/`*.db`. Se creó privado, se verificó, y luego se pasó a público.
- **Protecciones activas en GitHub**: secret scanning + push protection (bloquea empujar un
  secreto detectable en el futuro).
- Remotes: `origin` (GitHub, upstream de `master`) y `deploy` (JustRunMy.App, sin credenciales).
- **CI**: `.github/workflows/tests.yml` (ruff + pytest en Python 3.12, **sin secretos** — si
  algún día un test exige una API key real, es que se rompió el invariante del LLM stubbeado).
  Badge en el README. Verde desde `a79c60d`.

### Hallazgo al montar CI: el lint no era reproducible

CI salió rojo con el mismo código que pasaba en local. `ruff.toml` no declaraba `select`, así
que heredaba los **defaults de la versión instalada**, y `requirements.txt` no fija ruff
(`>=0.4`). CI instaló una ruff más nueva que la local (0.15.17) y sus defaults más amplios
dispararon `EXE001`/`PLW1510`/`BLE001` — reglas de estilo que la política escrita en el propio
`ruff.toml` dice que NO se imponen. Agujero preexistente que solo se hizo visible con CI: el
hook local podía estar verde mientras otra máquina fallaba. Arreglado con `select` explícito
(`F`, `E4`, `E7`, `E9`), verificado con la ruff local **y** con la última publicada.

### README: auditado contra el código (2026-07-28)

Se corrigieron 5 afirmaciones que el código no sostenía — la peor, "24/7 usado a diario por
dos personas", inventada y además contradicha por la acción pendiente de `PORT=8080`. Se
añadió lo que el repo ya tenía y el README escondía: evals con promptfoo, backup mensual,
dead-man's switch y health endpoint. **Pendiente de Dani:** una captura o GIF real del bot en
Telegram — es lo que más le falta al README y no se puede fabricar.

## Harness — subagentes y hooks

- **Hooks** (`.claude/settings.json`): `run_tests.py` (PostToolUse: lint+tests al editar `.py`)
  y `cierre_guard.py` (Stop: bloquea si hay código staged sin completar el cierre §4 —reviewer,
  history, current, commit—; ancla en *staged*, no en árbol sucio, para no ser ruidoso).
  Rationale del guard: `docs/desafios/cierre-guard.md`.
- `reviewer` (`.claude/agents/reviewer.md`): audita el **código** en cada cierre. Puerta dura
  (`APROBADO/BLOQUEADO`), obligatorio (`AGENTS.md` §4).
- `harness-reviewer` (`.claude/agents/harness-reviewer.md`): audita el
  **andamiaje** (CLAUDE.md, AGENTS.md, docs/, progress/, .claude/, hooks). **Consultivo**
  (hallazgos + recomendaciones, sin veredicto), **disparo manual** (Dani lo pide; no entra en
  el cierre automático), modelo `opus`. Su output lo persiste el lanzador en
  `progress/harness_review_<fecha>.md`. Rationale y por qué difiere del de código:
  `docs/desafios/harness-reviewer.md`. **No lo unifiques con el reviewer ni lo cablees al
  cierre** — las diferencias son deliberadas.

## Despliegue (JustRunMy.App, app `35448`)

- **Vivo** (verificado 2026-06-15): RUNNING, arranque limpio. En producción: tool calling
  estricto + `gpt-5.4-mini`, ruff/pre-push, dead-man's switch y backup mensual.
- **Redeploy:** commit en `master` + `git push <url-con-credenciales> HEAD:deploy` (rama
  `deploy`, **no** `master`/`main`). Panel → app `35448` → Deployment → sección "Deploy from Git".
  ⚠️ **Sin `-u`**: ese flag es lo que grababa la URL con contraseña en `.git/config`.
- **⚠️ CREDENCIAL DE DEPLOY PERDIDA (2026-07-28) — acción pendiente de Dani:** al publicar en
  GitHub se migró la contraseña del `.git/config` al almacén cifrado de Windows; JustRunMy.App
  la rechazó (401) y git la purgó del almacén con `credential reject`. **Recuperarla del panel**
  (Deployment → "Deploy from Git") y, ya que estaba en claro, **rotarla**. El bot en producción
  no se vio afectado: solo bloquea redesplegar.
  **VERIFICADO (2026-07-28):** JustRunMy.App **solo** autentica con la credencial incrustada en
  la URL; el flujo estándar (helper → 401 → reintento) NO funciona. No reintentar migrarla al
  almacén sin probar antes `git push --dry-run`. El remote `deploy` existe ya, sin credenciales.
- **Regla de oro (secretos):** `TELEGRAM_TOKEN`/`OPENAI_API_KEY` los pone Dani a mano en el
  panel; el agente **NO** llama a `jrnm_*env_var*` (ver `docs/desafios/mcp-secretos.md`).
  `CHAT_ID`/`LOG_LEVEL`/`DB_PATH` sí son aptos para MCP.
- **Persistencia:** volumen `/data` (id 33357) + `DB_PATH=/data/casita.db` en el panel.
- **Free App Timer — RESUELTO (opción B, 2026-06-16):** `bot.py` arranca un servidor HTTP
  mínimo en el puerto `PORT` (hilo daemon, responde 200 a cualquier GET). Puerto 8080
  configurado en el panel vía MCP (`jrnm_set_app_ports`). **Acción pendiente de Dani:**
  añadir `PORT=8080` en las env vars del panel y hacer redeploy. Con eso la plataforma
  pinguea el puerto y la app nunca se autopara.

## Frigo — alertas (2026-06-16)

Dos alertas proactivas por item, una sola vez cada una: "caduca mañana/hoy" (`alerta_enviada`,
umbral ≤ 1 día) y "ha caducado" (`alerta_caducado_enviada`, no autoborra — sugiere `quitar`).
Pendiente sin bloqueante: "sobra" asume cocinada hoy (+3 días); decisión de producto, no bug.

## Investigación de harness engineering — ENTREGADA (2026-06-30)

3 subagentes Sonnet (spawn puntual, `AGENTS.md §5`) por tipo de fuente. Salida en
`docs/research/harness/`: `A-empirico.md` (papers/benchmarks), `B-referentes.md`
(Anthropic/Cognition/OpenAI), `C-mecanismos.md` (hooks/skills/MCP/subagentes) y `SINTESIS.md`
(fusión, contradicciones y acciones). Citas de mayor peso verificadas a mano (Microsoft
`arXiv:2606.10209` y Anthropic "Effective harnesses for long-running agents": reales).

Conclusión: el harness actual está alineado con evidencia + consenso de industria; en enforcement
de cierre (hook `Stop`) va por delante del patrón publicado. **Dos mejoras baratas pendientes de
decisión de Dani** (no implementadas): (1) evaluar `@AGENTS.md` en CLAUDE.md para carga
determinista — ⚠️ verificar antes que el import no fuerce cargar AGENTS.md entero siempre, lo que
rompería la divulgación progresiva; (2) documentar en AGENTS.md la frontera entre `current.md`
(estado de producto, versionado) y auto memory `MEMORY.md` (aprendizajes del agente, local, no
versionado). Skills/slash commands: diferidos, sin tripwire. Detalle en `SINTESIS.md §3`.

## Otros pendientes

- **Eval 2.5 (opcional):** construir el provider Python que llame al `analizar_mensaje` real
  (tool calling) y re-medir contra `evals/frases.csv` (48 frases). Baseline viejo: 38/48; 4 de
  los 10 fallos eran el bug estructural ya arreglado. Decidir si renta frente a la cobertura
  de los tests de regresión.
- **`OPENAI_API_KEY` permisos:** si es "Read only", las llamadas al LLM fallarían — verificar
  que es "Write"/"All" cuando se pueda.
- **"sobra" asume hoy:** decisión de producto pendiente (ver backlog frigo arriba).

*Nota: "notas de voz" cancelado (2026-06-16, sesgado). "Añadir varios alimentos" implementado 2026-06-18 (cola secuencial).*

## Juego-regalo "Salvar la película" (2026-12-03) — PRIMERA VERSIÓN JUGABLE, ajeno al bot

Regalo para la madre de Dani e Inma: billetes a Nueva York, desvelados con un videojuego web
para móvil. **No toca `src/` ni el bot.** Todo vive en `regalo/`:

- `regalo/index.html` — el juego entero (un fichero, sin build; pixel art dibujado por código
  en un canvas 180×180, textos y botones en HTML). Personalización en el objeto `CONFIG` del
  principio (nombre, fechas, mensaje final, firma, preguntas personales).
- `regalo/marco.html` + `regalo/hacer-marco.js` → `regalo/marco.png`: imagen final para el marco digital.
- `regalo/smoke.test.js` — juega la partida completa en un iPhone emulado
  (`node regalo/smoke.test.js [carpeta_capturas]`; necesita Playwright, que el contenedor
  cloud trae; no forma parte de pytest).

Decisiones de Dani ya tomadas:
- Narrativa: ella es una directora de renombre contratada para salvar una superproducción
  desastrosa; cada misión es volver a rodar una escena y da un rollo. Ambientado en
  "Hollywood" a propósito, para no delatar el destino. **Nada de claquetas ni "¡acción!".**
- Personaje: mujer de mediana edad, melena canosa, mucho pecho.
- Escenas (homenajes sin nombrar la película): 1) La ventana indiscreta — **buscar parejas**
  (ventanas con persiana; la deducción con pistas no convenció y se quitó); 2) Annie Hall — verdadero/falso de cine + preguntas personales con 3 opciones
  ("mensaje de tus hijos"); 3) Desayuno con diamantes — fallos de raccord (diferencias);
  4) West Side Story — ritmo. King Kong descartado (delata el destino).
- Fácil: sin vidas, sin tiempo, sin game over.
- **Tono de los textos (2026-12-03, corrección de Dani):** castellano llano y corto, como
  hablaría la familia. Nada de frases de adorno ("giro de guion", "de leyenda", "haga magia").
  Las preguntas personales van casi literales a como las dictó Dani.
- **Pantalla de juego a todo el ancho del móvil** (Dani la veía pequeña). El canvas ocupa el
  ancho; en el quiz y al escribir la ciudad se recorta (`compact`) para dejar sitio al texto.
  El test comprueba 5 tamaños de móvil (320×568 a 412×915).
- El pecho exagerado de la protagonista es una broma familiar pedida por Dani; no rebajarlo.
  Por eso va **de perfil casi siempre** (`personSide`) y tiene una entrada a lo grande en la
  intro (`drawEntrada`: puertas, focos, alfombra roja, confeti).
- **Música de fondo:** Dani pidió las BSO reales de las películas. No se pueden usar (derechos
  de autor), así que hay melodías originales de 8 bits por escena (`TRACKS`), escritas sin
  poder oírlas: pendiente de que Dani diga si suenan bien.
- **Final (última decisión de Dani, todo en escenas animadas):** gracias y reverencias del
  productor → la película es un éxito y la nominan al Óscar → súplica para que vaya a la
  gala → limusina y alfombra roja con vestido rojo → gala: «Y el Óscar a la mejor directora
  es para…» → **apagón** (pantalla en negro, fin del juego). Versiones descartadas: adivinar
  la ciudad, sobre escondido, mensajes de los hijos, frío/caliente.
- **El regalo se desvela fuera del juego:** tras el apagón, la familia manda a un marco
  digital la imagen `regalo/marco.png` (1920×1080: estatuilla + "LA TETONA" + billetes a
  Nueva York). Se regenera con `node regalo/hacer-marco.js ["fechas"]` desde `marco.html`.
  **El juego nunca nombra Nueva York** (el test lo comprueba).
- **Nombre de la directora: "La Tetona"** (elegido por Dani; broma familiar).

Pendiente (preguntado a Dani, sin respuesta aún):
- Más preguntas personales (hay 4; la 4.ª con títulos y respuesta correcta por validar; Dani las va mandando de una en una).
- Que Dani oiga la música y diga si vale.
- Publicado como artifact privado de claude.ai; cada cambio hay que republicarlo.
