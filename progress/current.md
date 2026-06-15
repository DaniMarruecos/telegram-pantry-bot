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
- **DECIDIDO (Dani, 2026-06-15) — pendiente de implementar:** el frigo avisa **un único
  mensaje, un día antes de caducar, y no se vuelve a avisar** (un aviso/día sería ruido,
  silencio total se escapa). Esto define los números:
  - **Vida de la sobra = 3 días** se queda (coherente: cocinada hoy → avisa el día 2).
  - **Umbral de alerta pasa de `≤ 2` a `≤ 1`** (no `== 1`): "un día antes" en el caso
    normal, pero `<= 1` evita perder el aviso si el bot no corrió justo ese día (luego se
    marca como enviado y ya no re-alerta).
  - Sacar la condición a una función pura `fechas.toca_alerta_frigo(fecha_cad, hoy)`,
    simétrica a `toca_alerta_comida` (hoy está inline en `scheduler.py:44`).
  - Eliminar el placeholder `meses=0` al limpiar `presentacion.alerta_alimento`.
  - Pendiente: cambio en `fechas.py` + `scheduler.py` + `presentacion.py`, con
    sus tests (frigo a 1 día avisa; a 2 días NO avisa; caducado avisa una vez).

- **HECHO (2026-06-15, esta sesión)**: `consultar_alimento` ahora filtra por `ubicacion`.
  Antes, `db.buscar_alimentos`/`listar_alimentos` ignoraban el campo `ubicacion` que el
  LLM ya extraía (ver `llm.py` schema `consultar_alimento.ubicacion`) — "¿qué hay en la
  nevera?" devolvía congelador+frigo+despensa mezclados. Ahora `db.py` acepta
  `ubicacion: str | None` en ambas funciones, `handlers.consultar_alimento` y
  `dispatcher.py` lo propagan, y `presentacion.py` ajusta el texto de "vacío"/"no
  encontrado" ("el frigo"/"la despensa"/"el congelador" según corresponda — `None`
  preserva el texto anterior, "el congelador", sin romper tests existentes). +8 tests
  (db, presentación, handlers, dispatcher). 202 tests verdes.

- **HECHO (2026-06-15, esta sesión)**: `quitar` ahora también acepta `ubicacion` por
  item — mismo bug que el anterior, pero en escritura. El tool `quitar` en `llm.py` no
  tenía campo `ubicacion` (a diferencia de `consultar_alimento`/`anadir_alimento`): si
  "Pollo asado" estaba en el frigo y "Pechuga de pollo" en el congelador, "quita el
  pollo asado del frigo" no podía comunicar la ubicación, y si el nombre era ambiguo
  (`LIKE '%pollo%'` casa con ambos) el bot respondía "varios, sé más específico" aunque
  el usuario ya hubiera dicho dónde. Ahora cada item de `quitar` tiene
  `ubicacion: enum(congelador/frigo/despensa)|null`, `handlers.iniciar_quitar` lo pasa a
  `db.buscar_alimentos`, y `respuesta_no_encontrado_para_quitar` menciona el sitio si se
  dio (`None` preserva el texto anterior "ni en el congelador ni en el botiquín"). +4
  tests (schema en `test_llm.py`, presentación, handlers con fixture de "pollo" en dos
  sitios, dispatcher end-to-end). 209 tests verdes.

### Aviso de "ha caducado" (frigo) — DECIDIDO, pendiente de implementar

Dani (2026-06-15): además del aviso "1 día antes" (arriba), quiere un aviso cuando el
item YA caducó — "tipo: quito esto del frigo, ha caducado". Diseño (respeta invariantes,
sin maquinaria nueva):

- **No hay autoborrado** (invariante dura de `CLAUDE.md`: el bot nunca borra solo, nunca
  sin confirmación explícita). El aviso no borra; **sugiere** el comando que ya existe:
  > "⚠️ {nombre} en el frigo ha caducado. Si quieres, dime 'quita {nombre}' y lo elimino."
- **No hace falta un flujo de confirmación nuevo** (botones sí/no, estado por user_id):
  el scheduler manda el aviso de forma proactiva (push), sin que haya un mensaje del
  usuario al que atar un `user_id`/estado. El flujo `quitar` YA existe y YA confirma —
  reutilizarlo es más simple que construir un mecanismo paralelo.
- **Nueva columna** `alimentos.alerta_caducado_enviada INTEGER NOT NULL DEFAULT 0`
  (migración igual que las anteriores en `db.init_db`). Es un aviso DISTINTO al de "1 día
  antes" (`alerta_enviada`/ex-`alerta_7dias_enviada`): un item pasa primero por el aviso
  de "caduca mañana" y, si nadie hace nada, por el de "ha caducado" — cada uno se manda
  una sola vez.
- **`fechas.py`**: nueva función pura `alimento_caducado(fecha_cad, hoy) -> bool` =
  `dias_hasta(fecha_cad, hoy) < 0`.
- **Tests**: item que caduca mañana → solo el aviso "caduca en 1 día"; item caducado
  ayer y `alerta_caducado_enviada=0` → aviso "ha caducado" + sugerencia de `quitar`,
  marca el flag, no se repite al día siguiente.

### Backlog técnico frigorífico (deuda, no bloqueante)

Hallazgos de una revisión transversal (2026-06-15). Ninguno es urgente; ordenar por
cuándo convenga tocar esos ficheros.

1. **Bug de parseo `DD/MM` en `handlers._parsear_fecha_corta`** ([handlers.py:480](../src/handlers.py)):
   `anio = hoy.year if mes >= hoy.month else hoy.year + 1` compara solo el MES, no el
   día. Hoy 15/06: meter "10/06" (mismo mes, día ya pasado) da año actual → fecha de
   caducidad en el pasado → el item nace "caducado". Arreglo: construir la fecha con el
   año actual y, si resulta `< hoy`, sumar un año (comparando la fecha completa, no solo
   el mes).
2. **`date.today()` no usa `Europe/Madrid`** en `scheduler.enviar_alertas` ([scheduler.py:109](../src/scheduler.py)).
   Hoy es inocuo porque `hora_alertas` (11:00 Madrid) cae en el mismo día en UTC. Si
   algún día `hora_alertas` se mueve a la madrugada, `date.today()` (UTC) puede devolver
   el día anterior y desfasar los avisos de frigo un día. Calcular `hoy` con
   `datetime.now(_MADRID).date()`.
3. **"caduca en 0 día/s"** en `presentacion.alerta_alimento` ([presentacion.py:317](../src/presentacion.py)):
   cuando `dias_restantes == 0` el texto dice literalmente "0 día/s" en vez de "hoy".
4. **Nombre de columna desactualizado**: `alimentos.alerta_7dias_enviada` ahora también
   gobierna el aviso de frigo a 1 día (y, con la spec de arriba, habrá un
   `alerta_caducado_enviada` aparte). Renombrar a `alerta_enviada` (migración +
   `ALTER TABLE ... RENAME COLUMN`, como ya se hizo con `fecha_congelacion`).
5. **`despensa` está en el enum pero no en la presentación**: `linea_alimento` solo
   distingue `frigo` vs "todo lo demás" (que muestra "congelado"/"tiempo estimado de
   congelación superado"). Si se añade un item con `ubicacion="despensa"`, sale con
   lenguaje de congelador. No es bloqueante (nadie usa despensa todavía), pero si se
   activa, `linea_alimento` y los mensajes de "vacío" (ya corregidos arriba) necesitan
   una tercera rama.
6. **Asunciones de producto sin confirmar** (menores, anotar y seguir):
   - "Sobra" asume que se cocinó hoy (`hoy + 3 días`); si es de ayer, el margen real es
     de 2 días, no 3. Sin forma de decirlo hoy.
   - Si el usuario abandona el flujo "¿qué caducidad tiene? (envasado)", el item nunca
     se guarda (timeout de estado a 10 min). La sobra, en cambio, se guarda directa.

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

- **[NUEVA FEATURE] Añadir múltiples alimentos de golpe:** Cambiar el schema de `anadir_alimento` en `llm.py` para que acepte un array de items (igual que `quitar`), y adaptar `handlers.py` para iterar y confirmar/pedir fechas de todos a la vez. Resuelve el problema de "añade 250 gr de pollo y hamburguesas".
- Verificar permisos de `OPENAI_API_KEY`: si es "Read only" las llamadas al LLM fallarán
  (necesita "Write"/"All").
- `DB_PATH` sin apuntar a volumen persistente — sigue en default `casita.db`.
