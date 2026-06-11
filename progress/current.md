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

**Tests:** 154 verdes. **Último cierre:** despliegue real en JustRunMy.App funcionando —
ver estado y pendientes más abajo.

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


## Estado del despliegue (JustRunMy.App, app `35448`)

**El bot está vivo y funcionando** (verificado 2026-06-11): RUNNING, 0 reinicios, arranque
limpio, scheduler activo, LLM y Telegram responden.

**Redeploy resuelto de forma permanente:** panel → app `35448` → Deployment → sección
**"Deploy from Git"** (debajo de "Docker Push Deployment") → comando
`git push -u <url-con-credenciales> HEAD:deploy` (rama `deploy`, no `master`/`main`). Dani
tiene esa URL guardada como remote git local. Para cualquier fix futuro: commit en
`master` + ese mismo `git push ... HEAD:deploy`.

**Regla de oro:** las env vars secretas (`TELEGRAM_TOKEN`, `OPENAI_API_KEY`) las pone Dani
a mano en el panel. El agente NO llama a
`jrnm_set_env_vars`/`jrnm_update_env_var`/`jrnm_get_env_vars` (ver
`docs/desafios/mcp-secretos.md`). `CHAT_ID`/`LOG_LEVEL`/`DB_PATH` sí son aptos para MCP.

## Pendiente urgente — rotar `TELEGRAM_TOKEN` (comprometido)

`jrnm_get_app_logs` expuso el `TELEGRAM_TOKEN` en claro en el chat: `httpx` loguea a INFO
la URL completa de cada request (`https://api.telegram.org/bot<TOKEN>/...`). Arreglado el
logging (`_configurar_logging()` en `bot.py`, silencia `httpx` a `WARNING`), pero el token
actual sigue comprometido. Pasos:
1. Dani: BotFather → `/mybots` → bot Casita → API Token → Revoke → nuevo token.
2. Dani: panel JustRunMy.App → actualiza `TELEGRAM_TOKEN`.
3. Dani: `git push -u <url> HEAD:deploy` (lleva también el fix de logging a producción).

## Otros pendientes (sin tocar esta sesión)

- **Free App Timer:** el panel mostró "Free App Timer — Manual reset required" con cuenta
  atrás desde la creación de la app. Sin investigar — podría auto-parar el bot.
  Investigar (research-first): reset manual periódico, plan de pago, o Plan B (Hetzner,
  ver `tecnico.md`).
- Verificar permisos de `OPENAI_API_KEY`: si es "Read only" las llamadas al LLM fallarán
  (necesita "Write"/"All").
- `DB_PATH` sin apuntar a volumen persistente — sigue en default `casita.db`.
