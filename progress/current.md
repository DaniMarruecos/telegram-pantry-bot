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

**Tests:** 151 verdes. **Último cierre:** preparación de despliegue — `DB_PATH` configurable
+ script de build del artefacto (Fase 4, paso 2).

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
verdes. **Pendiente: commitear y `git push` al remote de JustRunMy.App para redeploy.**

**Regla de oro a partir de ahora:** las env vars secretas (`TELEGRAM_TOKEN`,
`OPENAI_API_KEY`) las pone Dani a mano en el panel web de JustRunMy.App. El agente NO
llama a `jrnm_set_env_vars`/`jrnm_update_env_var`/`jrnm_get_env_vars` (ver
`docs/desafios/mcp-secretos.md`). `CHAT_ID`/`LOG_LEVEL`/`DB_PATH` sí son aptos para MCP.

**Tareas pendientes:**
- **[Dani, panel web]** Configurar env vars: `TELEGRAM_TOKEN`, `CHAT_ID`, `OPENAI_API_KEY`,
  opcional `LOG_LEVEL`/`DB_PATH` → restart de la app (id `35448`).
- Apuntar `DB_PATH` al volumen persistente que dé el panel (sobrevivir a redeploys).
- `CHAT_ID`: averiguarlo una vez (`@userinfobot` o getUpdates). Decidido: hardcodear en env,
  no montar `/start`.
- Smoke test manual: mensaje desde el grupo, verificar respuesta del bot.

**⚠️ Riesgo nuevo sin investigar:** las propiedades de la app incluyen
`com.deploy-f.no_ping_stop_at_ts` = creación + 3 días, y `com.jrnm.computed.pinging_required:
true`. Sugiere que el plan gratis podría requerir un "ping" periódico o parar la app a las
72h — contradiría la asunción "always-on" de más arriba. Investigar (research-first) una vez
el bot arranque bien y antes de esa fecha límite.

**Posible secreto adicional expuesto:** si en la sesión de despliegue se llamó a
`jrnm_get_app_deploy_info_using_git` (devuelve URL git con credenciales embebidas), esa
credencial de push quedó en el chat de esa sesión. Menor severidad que los tokens del bot,
pero revisar si conviene regenerarla.
