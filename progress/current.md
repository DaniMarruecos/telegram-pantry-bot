# Estado del proyecto

> Este fichero se actualiza al cerrar cada feature. Es lo único que necesitas leer
> para retomar. Lee `history.md` solo si necesitas un detalle histórico concreto.
> No lo vacíes — contiene el estado vivo.

## Qué hay construido (src/)

| Fichero | Qué hace |
|---|---|
| `fechas.py` | Lógica pura de caducidad/alertas (sin BD, sin LLM) |
| `db.py` | Capa SQLite: alimentos, medicamentos, reglas_caducidad, config |
| `llm.py` | Puerta única al LLM (OpenAI **Responses API + tool calling `strict`**, modelo `gpt-5.4-mini`). `analizar_mensaje` clasifica+extrae en 1 llamada. `LLMError` → "sistema caído" |
| `presentacion.py` | Datos → texto español para el usuario + textos de alertas diarias |
| `handlers.py` | Lectura (consultar) + escritura (añadir/quitar) con flujos multi-turno |
| `dispatcher.py` | Entrada del bot, aislado de Telegram: flujo activo → continuar; si no → LLM |
| `estado.py` | `GestorEstado`: estado conversacional en memoria, thread-safe, timeout 10 min |
| `scheduler.py` | `recopilar_alertas` + `arrancar_scheduler`: alertas diarias con APScheduler/JobQueue |
| `bot.py` | Polling Telegram, filtro chat_id, arranca scheduler; punto de entrada con `main()` |

**Tests:** 192 verdes. **Último cierre:** despliegue real en JustRunMy.App funcionando —
ver estado y pendientes más abajo.

## Decisiones relevantes

- `alimentos` tiene columnas `ubicacion` (DEFAULT 'congelador') y `fecha_caducidad` (NULL por defecto) para soportar frigorífico y despensa.
- La caducidad en el congelador no se almacena: se calcula en runtime con `fechas.py`. La del frigo sí se guarda en `fecha_caducidad` (ya sea introducida manualmente, o +3 días si es sobra).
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

**El bot está vivo y funcionando** (verificado 2026-06-15): RUNNING, 0 reinicios, arranque
limpio (uptime fresco tras redeploy). En producción desde hoy: tool calling estricto +
`gpt-5.4-mini`, ruff/pre-push, dead-man's switch y backup mensual (commits `46d7fac`,
`a1769e7`, `3aef063` + fix de logging `50b351e`, todos pusheados a `deploy`).

**Redeploy resuelto de forma permanente:** panel → app `35448` → Deployment → sección
**"Deploy from Git"** (debajo de "Docker Push Deployment") → comando
`git push -u <url-con-credenciales> HEAD:deploy` (rama `deploy`, no `master`/`main`). Dani
tiene esa URL guardada como remote git local. Para cualquier fix futuro: commit en
`master` + ese mismo `git push ... HEAD:deploy`.

**Regla de oro:** las env vars secretas (`TELEGRAM_TOKEN`, `OPENAI_API_KEY`) las pone Dani
a mano en el panel. El agente NO llama a
`jrnm_set_env_vars`/`jrnm_update_env_var`/`jrnm_get_env_vars` (ver
`docs/desafios/mcp-secretos.md`). `CHAT_ID`/`LOG_LEVEL`/`DB_PATH` sí son aptos para MCP.

## Persistencia de datos — EN CURSO (2026-06-11, sesión 3)

- ✅ Volumen `/data` añadido a la app `35448` vía `jrnm_add_app_volume` (id `33357`).
- ❌ **BLOQUEADO**: `jrnm_update_env_var(DB_PATH=/data/casita.db)` falló dos veces con
  error genérico (sin id y con `id:0`) — ver
  `justrunmyapp-mcp-blocked-actions` (memoria). Mismo patrón que los bloqueos de
  redeploy de la sesión anterior: el clasificador de Claude Code bloquea
  `*env_var*` categóricamente, sin distinguir secreto/no-secreto, contradiciendo
  `docs/desafios/mcp-secretos.md`.
- **Pendiente para Dani**: panel JustRunMy.App → app `35448` → Environment Variables →
  añadir `DB_PATH=/data/casita.db` → reiniciar la app (`jrnm_start_or_restart_app` o
  desde el panel). Tras esto, `init_db` creará el esquema en el volumen persistente y
  sobrevivirá a futuros restarts/redeploys. **No hay datos reales que perder todavía**
  (deploy de hoy, solo smoke test).

## Free App Timer — INVESTIGADO, confirma la sospecha de Dani

`jrnm_get_user_apps` devuelve las propiedades del free tier:
- `com.jrnm.computed.free_tier_bound = true`, `pinging_required = true`.
- `com.jrnm.computed.ping_interval = 3.00:00:00` (3 días).
- `com.deploy-f.no_ping_stop_at_ts`: la app se **autopara** si no recibe un "ping" en
  ese intervalo (actualmente ~2026-06-14T15:23Z, quedan ~2d21h desde ahora).
- `com.deploy-f.last_ping_ts = 2026-06-11T15:23:27Z` — el restart de hoy (17:39) **no**
  actualizó este timestamp, así que el redeploy/restart no cuenta como "ping".
- La app tiene `portsCount: 0` (bot de polling, sin puerto HTTP) → la plataforma no
  tiene nada que pinguear automáticamente. Sin acción, **se autoparará en ~3 días**.

**No investigado todavía**: qué cuenta exactamente como "ping" (¿botón manual en el
panel, alguna tab no explorada, o un endpoint HTTP que la plataforma golpea si hay
puerto configurado?). Sin docs públicas (web fetch a justrunmy.app/docs y al bucket de
docs estático fallaron: 404/403). Decisión pendiente con Dani:
- **A.** Reset manual cada ~3 días desde el panel (tedioso, choca con "cero
  mantenimiento activo" de `producto.md`).
- **B.** Añadir un mini servidor HTTP (`/health`) en un hilo dentro de `bot.py` +
  configurar un puerto en el panel (`jrnm_set_app_ports`, no-secreto) para que la
  plataforma pueda pinguear automáticamente. Cambio de código pequeño y reversible,
  pero toca arquitectura de despliegue — decidir antes de implementar.
- **C.** Plan de pago de JustRunMy.App (sin `free_tier_bound`).
- **D.** Plan B de `tecnico.md`: Hetzner Cloud.

## `TELEGRAM_TOKEN` — RESUELTO (2026-06-15)

- ✅ Dani rotó el token en BotFather y lo actualizó en el panel.
- ✅ Dani hizo `git push deploy master:deploy` — lleva a producción el fix de logging
  (`50b351e`) + los 3 commits de la sesión 4 (`46d7fac`, `a1769e7`, `3aef063`).
- ✅ Verificado tras el push: `jrnm_get_app_status` → `RUNNING`, `restarts: 0`,
  `uptime: 44s` (arranque limpio y reciente, redeploy ok).
- ⚠️ **No se pudo verificar vía `jrnm_get_app_logs`**: el clasificador de Claude Code
  ahora bloquea esa tool en esta app específicamente para no volver a exponer el token
  rotado (la sesión documentó el leak anterior). Esto es la protección funcionando
  correctamente, no un bug. Si Dani quiere confirmar que `httpx` ya no loguea el token
  en claro, puede mirar los logs él mismo en el panel — el fix es un cambio de una
  línea ya revisado (`_configurar_logging()` en `bot.py`).

## Plan maestro (2026-06-12, sesión 4) — orden con dependencias

Salió de una auditoría research-first (fuentes: doc oficial OpenAI function calling,
12-Factor Agents, guías de harness engineering de Anthropic/HumanLayer/Fowler).
Rationale completo discutido en sesión; aquí solo el qué y el porqué corto.

### Fase 0 — Seguridad y árbol limpio (bloqueante, antes de cualquier refactor)

- [x] **0.1 HECHO (Dani, 2026-06-15)** Rotar `TELEGRAM_TOKEN` + push a `deploy` — fix de
  logging ya en producción, ver sección "RESUELTO" arriba.
- [x] **0.2 HECHO (46d7fac)** Fix huérfano de `handlers.py` (`_es_confirmacion` con
  signos de puntuación) cerrado con test + reviewer.
- [x] **0.3 HECHO** `DB_PATH=/data/casita.db` — ya estaba correcto, confirmado 2026-06-15.

### Fase 1 — Medir antes de cambiar (eval del clasificador) — BASELINE HECHO

- [x] **1.1+1.2 HECHOS (2026-06-15)** `evals/frases.csv` ampliado a 48 frases (28 semilla
  + 20 de Dani/agente, lenguaje familiar real con typos: "Que hay en el congelar?",
  "échale un vistazo a la nevera porfa", etc.). Baseline corrido contra el
  clasificador VIEJO (`gpt-4o-mini`, `json_object`, pre-tools):
  ```
  npx promptfoo@latest eval -c evals/promptfooconfig.yaml --env-file .env
  ```
  **Resultado: 38/48 (79.17%)**. De los 10 fallos:
  - **4/10 (40%) son exactamente el bug estructural ya arreglado** ("¿qué hay en el
    congelador?", "enséñame el congelador", "Que hay en el congelar?", "échale un
    vistazo a la nevera porfa" → los 4 caen a `no_entendido` en vez de
    `consultar_alimento`). El nuevo `consultar_alimento` con `ubicacion` enum +
    `busqueda` separado hace esto estructuralmente imposible (ver
    `test_analizar_mensaje_ubicacion_no_contamina_busqueda`).
  - 3/10 son entidad "contaminada" con ruido ("filetes de merluza" en vez de
    "merluza", "espinacas congeladas" en vez de "espinacas", "yogur" vs "yogures") —
    la separación `nombre`/`cantidad`/`unidad` del nuevo schema apunta a mejorar esto
    también, pero no está medido.
  - 3/10 son confusión semántica fina (quitar vs consultar_medicamento, entidad
    "dolor" vs "garganta") — no atacado por el refactor de schemas, requeriría
    ejemplos few-shot adicionales en `SISTEMA_CLASIFICADOR`.
  - Artefacto JSON del run no se commitea (`.gitignore`: `evals/results-*.json`).
- Artefacto JSON del run no se commitea (`.gitignore`: `evals/results-*.json`).
- [ ] **2.5 pendiente**: construir el escenario "arquitectura nueva" (provider que
  llame a `src/llm.py::ClienteLLM.analizar_mensaje` real vía tool calling) y
  re-medir contra las mismas 48 frases. Requiere un provider Python custom para
  promptfoo (la salida ya no es un único `entidad`, varía por tool) — trabajo de
  ingeniería no trivial, pendiente de decidir si vale la pena vs. la cobertura ya
  dada por los tests de regresión unitarios.
- **Por qué primero:** sin métrica base no se puede demostrar que el refactor mejora.
  Nota: OpenAI Evals (plataforma) está deprecada (cierre nov 2026) — por eso promptfoo.

### Fase 1.5 — Soporte Frigorífico (MVP Completado 2026-06-15)

- **HECHO**: `alimentos` ahora soporta `ubicacion` (enum: congelador, frigo, despensa) y guarda `fecha_caducidad` cuando es `frigo`.
- **Lógica implementada**:
  - `sobra`: caducidad fijada a 3 días automáticamente (vía datetime.timedelta).
  - `envasado`: handler lanza un turno para preguntar la caducidad (formato `DD/MM` con parseador propio).
  - `presentacion.py` muestra la ubicación y caducidad para elementos de la nevera, y alerta si caducan pronto.
  - El scheduler (`scheduler.py`) alerta los items de frigo cuando `fecha_caducidad` está a
    **≤ 2 días** (umbral hardcodeado, distinto del de 7 días del congelador).
- **Pendiente de confirmar con Dani**: los números `3 días` (caducidad por defecto de una
  "sobra") y `2 días` (umbral de alerta del frigo) son una primera estimación del junior,
  no vienen de `tecnico.md`/`producto.md` (no hay regla ahí). Con 3 días de vida y alerta a
  2, el margen de aviso es de solo 1 día para sobras — revisar si es el comportamiento
  deseado o si conviene ajustar alguno de los dos números.

### Fase 2 — Salto de calidad: tool calling con schemas estrictos

- [x] **2.1-2.4 HECHOS (2026-06-12)** — ver review_tool_calling.md. Notas:
  `ubicacion` se EXTRAE (evita que contamine `busqueda`, que era el bug) pero
  todavía no FILTRA la consulta (db.buscar_alimentos no filtra por ubicación —
  mejora futura si se quiere). `parsear_*`/`clasificar_intencion` eliminados.
  Cantidades negativas clampeadas en handlers (hallazgo del reviewer).
- [ ] ~~**2.1 (agente)**~~ Migrar `llm.py` a Responses API + tools con `strict: true`:
  un tool por intención; `ubicacion` como **enum** separado de `busqueda` (hace
  estructuralmente imposible el bug "¿qué queda en el congelador?" → busca el alimento
  'congelador'); descripciones por parámetro con semántica de null explícita.
  Fusiona `analizar_mensaje`+`parsear_*` en UNA llamada. `inferir_categoria` y
  `estimar_meses` quedan como llamadas separadas (ocurren en otro punto del flujo).
- [ ] **2.2 (agente)** `dispatcher.py`: despachar por nombre de tool + args tipados.
  Handlers casi intactos. **El control sigue en código** (invariantes de borrado/
  confirmación NO se mueven al LLM — validado por 12-Factor Agents).
- [ ] **2.3 (agente)** Actualizar `MODELO` (gpt-4o-mini tiene 2 generaciones de retraso).
  Clase **mini**, no nano: el cuello de botella es comprensión, no coste. Verificar
  nombre/precio vigente al implementar (web search, no memoria).
- [ ] **2.4 (agente)** Adaptar tests (cambia la forma del stub) → verde → reviewer → commit.
- [ ] **2.5 (agente)** Re-correr eval vs base. Fallos restantes → ejemplos few-shot al
  prompt → re-medir. Deploy: `git push <url> HEAD:deploy`.

### Fase 3 — Harness: capas de verificación que faltan

- [x] **3.1 HECHO (2026-06-12)** `ruff` instalado (`ruff.toml` mínimo: solo errores,
  no estilo) y cableado en `scripts/run_tests.py`: el hook ahora corre lint→tests.
  Pescó 5 problemas reales el primer día.
- [x] **3.2 HECHO (2026-06-12)** Gate `pre-push` (pytest + ruff) versionado en
  `scripts/hooks/pre-push` e instalado con `git config core.hooksPath scripts/hooks`.
  **OJO: en un clone nuevo hay que repetir ese `git config`** (config local, no viaja).
- [x] ~~**3.3**~~ FALSA ALARMA: el filtro `.py` ya existía dentro de `run_tests.py:30`.

### Fase 4 — Operación: visibilidad y datos

- [x] **4.1 HECHO (2026-06-12)** Dead-man's switch: `scheduler.ping_healthcheck()` —
  el job diario de alertas hace GET a `HEALTHCHECK_URL` (opcional, ver `.env.example`)
  al terminar. Nunca lanza: las alertas no dependen del monitor. Código en producción
  y listo (sin `HEALTHCHECK_URL` simplemente no hace nada).
  **2026-06-15: Dani decide NO configurar healthchecks.io por ahora** ("no me renta") —
  quiere otra solución, a discutir más adelante. Detectar caída ≠ evitarla: la decisión
  del timer sigue en 4.3.
- [x] **4.2 HECHO (2026-06-12)** Backup mensual (día 1, misma hora que las alertas):
  `scheduler.enviar_backup` manda la BD como documento al chat autorizado usando
  `Connection.backup` de SQLite (snapshot íntegro, no copia a pelo). Restaurar =
  descargar el fichero del chat y apuntarle `DB_PATH`.
- [ ] **4.3 (Dani decide)** Free App Timer: opción A/B/C/D (ver sección abajo). La B
  (mini endpoint HTTP) convive bien con 4.1.

**Reglas transversales:** cada paso de código con su test; reviewer en cada cierre;
este fichero se actualiza al completar cada casilla.

## Otros pendientes (sin tocar esta sesión)

- Verificar permisos de `OPENAI_API_KEY`: si es "Read only" las llamadas al LLM fallarán
  (necesita "Write"/"All").
- `DB_PATH` sin apuntar a volumen persistente — sigue en default `casita.db`.
