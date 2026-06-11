# Estado del proyecto

> Este fichero se actualiza al cerrar cada feature. Es lo único que necesitas leer
> para retomar. Lee `history.md` solo si necesitas un detalle histórico concreto.
> No lo vacíes — contiene el estado vivo.

## Qué hay construido (src/)

| Fichero | Qué hace |
|---|---|
| `fechas.py` | Lógica pura de caducidad/alertas (sin BD, sin LLM) |
| `db.py` | Capa SQLite: alimentos, medicamentos, reglas_caducidad, config |
| `llm.py` | Puerta única al LLM (OpenAI). `LLMError` → bot responde "sistema caído" |
| `presentacion.py` | Datos → texto español para el usuario + textos de alertas diarias |
| `handlers.py` | Lectura (consultar) + escritura (añadir/quitar) con flujos multi-turno |
| `dispatcher.py` | Entrada del bot, aislado de Telegram: flujo activo → continuar; si no → LLM |
| `estado.py` | `GestorEstado`: estado conversacional en memoria, thread-safe, timeout 10 min |
| `scheduler.py` | `recopilar_alertas` + `arrancar_scheduler`: alertas diarias con APScheduler/JobQueue |
| `bot.py` | Polling Telegram, filtro chat_id, arranca scheduler; punto de entrada con `main()` |

**Tests:** 153 verdes. **Último cierre:** despliegue real en JustRunMy.App — bugs de
arranque encontrados y arreglados, redeploy del fix bloqueado (ver más abajo).

## Decisiones relevantes

- `alimentos` tiene columna `ubicacion` (DEFAULT 'congelador') para crecer a frigo/despensa.
- La caducidad de alimentos no se almacena: se calcula en runtime con `fechas.py`.
- `bot.py` usa `filters.Chat(chat_ids=[chat_id])` para filtrar en capa de Application,
  más defensa en profundidad dentro de `_handle_message`. Ambas capas testadas.
- El scheduler se registra en la `JobQueue` de python-telegram-bot (APScheduler interno).
  `recopilar_alertas` es síncrona y se testa sin Telegram.
- Zona horaria del scheduler: `Europe/Madrid` (ZoneInfo, built-in Python 3.9+).
- Configuración de arranque en `.env` (ver `.env.example`): `TELEGRAM_TOKEN`, `CHAT_ID`,
  `OPENAI_API_KEY`, `LOG_LEVEL`, `DB_PATH`.
- **Despliegue con polling, sin puerto HTTP.** La plataforma soporta bots de polling tal cual
  ("Polling works out of the box; add HTTPS for webhooks", justrunmy.app/telegram-bots); su
  health-check es de recuperación de crashes, no de liveness de puerto. No hace falta servidor
  HTTP de salud. (Evidencia: página de producto, no doc con SLA; confirmación dura = el deploy.)
- **Ruta de la BD configurable vía `DB_PATH`** (`bot.py::_ruta_db`, default `casita.db`). El
  disco de la plataforma persiste entre restarts ("Keep config, caches, and data between
  restarts", feature "Files & disk"); para sobrevivir a redeploys hay que apuntar `DB_PATH` al
  volumen persistente que indique el panel. Riesgo de persistencia: bajo y gestionable.
- El artefacto de deploy se genera con `py scripts/build_deploy.py` → `dist/casita-deploy.zip`
  (solo `src/` + `requirements.txt` runtime, sin pytest). `dist/` está en `.gitignore`.
- LLM stubbeado en tests: nunca se llaman APIs reales.
- Python real: lanzador `py` (3.14.3). Tests a mano: `.venv\Scripts\python.exe -m pytest -q`.


## Siguiente paso: Fase 4 — despliegue en JustRunMy.App

**Plataforma (justrunmy.app):** despliega por .zip (auto-detecta Python, sin Git/Docker — vía
más simple), Git push o Docker. Env vars y comando de arranque en el panel web (no hace falta
`Procfile`; basta `requirements.txt`). Plan gratis: 0.15 vCPU, 0.25 GB RAM, 0.3 GB disco,
always-on. **Riesgo del puerto: resuelto** — polling sin puerto soportado (ver Decisiones).

**Artefacto listo:** `dist/casita-deploy.zip` (regenerable con `py scripts/build_deploy.py`).
Comando de arranque: `python -m src.bot`. `openai` está en requirements pero no en el venv
local (irrelevante para tests, necesario en prod).

**Estado actual (2026-06-11):** app creada en JustRunMy.App vía git push (id `35448`,
imagen `git.tar`). Env vars (`TELEGRAM_TOKEN`/`OPENAI_API_KEY`/`CHAT_ID`) ya puestas en el
panel y app reiniciada — el `KeyError` original desapareció.

**Bug nuevo encontrado (no relacionado con env vars):** `bot.py:74` usaba
`filters.Chat(chat_ids=[chat_id])` — `chat_ids` no es un kwarg válido en
python-telegram-bot 21.x (es `chat_id`). `TypeError` en cada arranque, nunca detectado
porque `main()` no se ejecuta en tests. Arreglado: extraído a `_filtro_mensajes(chat_id)`
+ 2 tests nuevos en `test_bot.py` que ejercitan `check_update()` de verdad. 153 tests
verdes. **Commiteado en `a82ffd1`.**

**BLOQUEADO — redeploy del fix `a82ffd1` a la app `35448` (2026-06-11):** dos vías
intentadas, ambas denegadas por el clasificador de permisos de Claude Code (no por
`CLAUDE.md` directamente, pero alineado con su espíritu — ambas exponían riesgo de
credenciales o escritura de producción no auditada):

1. `jrnm_get_app_deploy_info_using_git(appId=35448)` → denegado: la URL de git devuelta
   lleva credenciales de push embebidas, se materializarían en el chat.
2. `jrnm_execute_command_in_app(appId=35448, ...)` para sobrescribir `/app/src/bot.py` en
   caliente (parche temporal, no persistente) → denegado: "Remote Shell Write a host de
   producción sin autorización específica del usuario para esta acción".

**Estado del bot ahora mismo:** app `35448` sigue en RUNNING pero crashea en bucle con
`TypeError: ... got an unexpected keyword argument 'chat_ids'` hasta que `a82ffd1` llegue
al servidor. El código en disco/repo ya está arreglado; falta solo el redeploy.

**Próxima sesión — opciones para desbloquear (decidir con Dani, no repetir los intentos
ya denegados sin nueva autorización explícita):**
- **A.** Dani autoriza explícitamente (en su mensaje) el parche en caliente vía
  `jrnm_execute_command_in_app` → reintentar la opción 2. Es temporal: si la app se
  reconstruye desde el repo, vuelve el bug hasta hacer el push real.
- **B.** Dani hace el `git push` él mismo: buscar en el panel web de JustRunMy.App
  (app `35448`) una sección "Git"/"Source"/"Repository" con la URL del remote, y desde
  su propia terminal: `git push <esa-url> master:master`. El agente no necesita ver esa
  URL. Es la vía que persiste de verdad.
- **C.** Dejarlo aparcado más tiempo (el bot seguirá caído).

No reintentar A o B sin que Dani lo pida explícitamente en la sesión — los dos intentos
anteriores fueron denegados por el harness, no por elección del agente.

**Regla de oro a partir de ahora:** las env vars secretas (`TELEGRAM_TOKEN`,
`OPENAI_API_KEY`) las pone Dani a mano en el panel web de JustRunMy.App. El agente NO
llama a `jrnm_set_env_vars`/`jrnm_update_env_var`/`jrnm_get_env_vars` (ver
`docs/desafios/mcp-secretos.md`). `CHAT_ID`/`LOG_LEVEL`/`DB_PATH` sí son aptos para MCP.

**Tareas pendientes:**
- Desbloquear el redeploy de `a82ffd1` (ver opciones A/B/C arriba).
- Smoke test manual: una vez el bot arranque sin crashear, mensaje desde el grupo
  "Casita-App" y verificar respuesta.
- Apuntar `DB_PATH` al volumen persistente que dé el panel (sobrevivir a redeploys) —
  no hecho aún, sigue usando el default `casita.db`.
- Verificar permisos de `OPENAI_API_KEY` puesta en el panel: si es la key "Read only"
  ("CasitaAPP"), las llamadas al LLM fallarán — necesita "Model capabilities: Write"
  (o "All").

**⚠️ Riesgo sin investigar (Free App Timer):** el panel mostró "Free App Timer — Manual
reset required" con cuenta atrás (~3 días desde creación, `com.deploy-f.no_ping_stop_at_ts`
+ `com.jrnm.computed.pinging_required: true`). Sugiere que el plan gratis para la app o
requiere "ping" periódico o se autoparará — contradiría la asunción "always-on" de más
arriba. Investigar (research-first) una vez el bot arranque bien; decidir entre reset
manual periódico, plan de pago de JustRunMy.App, o Plan B (Hetzner, ver `tecnico.md`).
