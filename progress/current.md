# Estado del proyecto

> Foto viva: qué existe y qué viene. Se actualiza al cerrar cada feature; **nunca se vacía**.
> Detalle histórico en `history.md` (append-only, léelo con `grep`). Qué hace cada módulo de
> `src/` lo responde el propio código (docstrings) + el mapa de `AGENTS.md §2`; no se duplica aquí.

## Qué hay vivo

Bot completo y desplegado: lectura (consultar) y escritura (añadir/quitar) de alimentos y
medicamentos con flujos multi-turno, alertas diarias (scheduler) y backup mensual. Soporte de
ubicación (`congelador`/`frigo`/`despensa`), con caducidad almacenada para el frigo.
**209 tests verdes** (LLM stubbeado, nunca se llama a la API real).

Esquema de BD y modelo LLM viven en `tecnico.md` (reconciliado 2026-06-16 con el código:
`gpt-5.4-mini` + Responses API/tool calling estricto; `alimentos` con
`ubicacion`/`fecha_entrada`/`fecha_caducidad`).

## Harness — subagentes

- `reviewer` (`.claude/agents/reviewer.md`): audita el **código** en cada cierre. Puerta dura
  (`APROBADO/BLOQUEADO`), obligatorio (`AGENTS.md` §4).
- `harness-reviewer` (`.claude/agents/harness-reviewer.md`, nuevo 2026-06-16): audita el
  **andamiaje** (CLAUDE.md, AGENTS.md, docs/, progress/, .claude/, hooks). **Consultivo**
  (hallazgos + recomendaciones, sin veredicto), **disparo manual** (Dani lo pide; no entra en
  el cierre automático), modelo `opus`. Su output lo persiste el lanzador en
  `progress/harness_review_<fecha>.md`. Rationale y por qué difiere del de código:
  `docs/desafios/harness-reviewer.md`. **No lo unifiques con el reviewer ni lo cablees al
  cierre** — las diferencias son deliberadas.

## Despliegue (JustRunMy.App, app `35448`)

- **Vivo** (verificado 2026-06-15): RUNNING, arranque limpio. En producción: tool calling
  estricto + `gpt-5.4-mini`, ruff/pre-push, dead-man's switch y backup mensual.
- **Redeploy:** commit en `master` + `git push -u <url-con-credenciales> HEAD:deploy` (rama
  `deploy`, **no** `master`/`main`). Dani tiene esa URL como remote local. Panel → app `35448`
  → Deployment → sección "Deploy from Git".
- **Regla de oro (secretos):** `TELEGRAM_TOKEN`/`OPENAI_API_KEY` los pone Dani a mano en el
  panel; el agente **NO** llama a `jrnm_*env_var*` (ver `docs/desafios/mcp-secretos.md`).
  `CHAT_ID`/`LOG_LEVEL`/`DB_PATH` sí son aptos para MCP.
- **Persistencia:** volumen `/data` (id 33357) + `DB_PATH=/data/casita.db` en el panel.
- **Free App Timer — RESUELTO (opción B, 2026-06-16):** `bot.py` arranca un servidor HTTP
  mínimo en el puerto `PORT` (hilo daemon, responde 200 a cualquier GET). Puerto 8080
  configurado en el panel vía MCP (`jrnm_set_app_ports`). **Acción pendiente de Dani:**
  añadir `PORT=8080` en las env vars del panel y hacer redeploy. Con eso la plataforma
  pinguea el puerto y la app nunca se autopara.

## Frigo — alertas VIVAS (2026-06-16)

Dos alertas proactivas, cada una una sola vez por item:

- **"Caduca mañana/hoy"** (`alerta_enviada`): `fechas.toca_alerta_frigo(fecha_cad, hoy)`,
  umbral `<= 1`. Función pura en `fechas.py`, simétrica a `toca_alerta_comida`.
- **"Ha caducado"** (`alerta_caducado_enviada`): `fechas.alimento_caducado(fecha_cad, hoy)`,
  texto con sugerencia de `quitar` — no autoborra. Columna nueva con migración en `db.init_db`.

Columna `alerta_7dias_enviada` renombrada a `alerta_enviada` (migración `RENAME COLUMN`).

## Backlog técnico frigo — resuelto 2026-06-16

Los 5 bugs de la revisión 2026-06-15 están cerrados:
1. ✅ Parseo `DD/MM` — compara fecha completa, no solo mes.
2. ✅ Timezone — `scheduler.enviar_alertas` usa `datetime.now(_MADRID).date()`.
3. ✅ "0 día/s" → "hoy" / "mañana" en `presentacion.alerta_alimento`.
4. ✅ `alerta_7dias_enviada` → `alerta_enviada` (migración `RENAME COLUMN`).
5. ✅ `linea_alimento` tiene tercera rama `despensa` (no muestra "congelado").

Pendiente sin bloqueante: "sobra" asume cocinada hoy (+3 días); si es de ayer el margen real
es 2. Decisión de producto, no un bug técnico.

## Otros pendientes

- **Eval 2.5 (opcional):** construir el provider Python que llame al `analizar_mensaje` real
  (tool calling) y re-medir contra `evals/frases.csv` (48 frases). Baseline viejo: 38/48; 4 de
  los 10 fallos eran el bug estructural ya arreglado. Decidir si renta frente a la cobertura
  de los tests de regresión.
- **`OPENAI_API_KEY` permisos:** si es "Read only", las llamadas al LLM fallarían — verificar
  que es "Write"/"All" cuando se pueda.
- **"sobra" asume hoy:** decisión de producto pendiente (ver backlog frigo arriba).

*Nota: "añadir varios alimentos" y "notas de voz" cancelados (2026-06-16, sesgados).*
