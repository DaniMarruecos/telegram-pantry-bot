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
- **Persistencia:** volumen `/data` (id 33357) + `DB_PATH=/data/casita.db` en el panel —
  confirmado correcto 2026-06-15. Sin servidor HTTP de salud (bot de polling; la plataforma
  recupera de crashes, no checa liveness de puerto).
- ⚠️ **Free App Timer (sin resolver):** el plan gratis autopara la app si no recibe "ping" en
  ~3 días (`free_tier_bound=true`, `ping_interval=3d`). Es un bot de polling (`portsCount: 0`)
  → no hay puerto que la plataforma pinguee sola. **Los timestamps investigados el 2026-06-11
  (`no_ping_stop_at_ts ~2026-06-14`) ya caducaron: re-verificar el estado real de la app antes
  de nada.** No se confirmó qué cuenta exactamente como "ping" (sin docs públicas; web fetch
  404/403). Decisión pendiente con Dani:
  - **A.** Reset manual cada ~3 días desde el panel (choca con "cero mantenimiento" de `producto.md`).
  - **B.** Mini endpoint HTTP `/health` en un hilo dentro de `bot.py` + puerto en el panel
    (`jrnm_set_app_ports`, no-secreto) para ping automático. Cambio pequeño y reversible que
    toca arquitectura de despliegue; convive bien con el dead-man's switch.
  - **C.** Plan de pago (sin `free_tier_bound`). **D.** Hetzner Cloud (plan B de `tecnico.md`).

## Frigo — alerta básica VIVA; refinamiento DECIDIDO pendiente

**Lo que ya funciona** (verificado en código): el frigo guarda `fecha_caducidad` y el scheduler
avisa **una vez** cuando faltan `<= 2` días (inline en `scheduler.py`, mensaje único vía
`presentacion.alerta_alimento`, marca `alerta_7dias_enviada`). `presentacion.linea_alimento`
muestra "caduca en N día/s ⚠️" para frigo.

**Refinamiento DECIDIDO (Dani, 2026-06-15), pendiente:** dos avisos **distintos**, cada uno una
sola vez por item, proactivos del scheduler (push, sin flujo de confirmación nuevo). Un item pasa
primero por "caduca mañana" y, si nadie actúa, por "ha caducado".

**1. "Caduca mañana"** (ajuste del aviso que ya existe):
- Sacar la condición inline de `scheduler.py` a una función pura `fechas.toca_alerta_frigo(fecha_cad,
  hoy)`, simétrica a `toca_alerta_comida`. **Bajar el umbral de `<= 2` a `<= 1`** (no `== 1`: así no
  se pierde el aviso si el bot no corrió justo ese día; luego se marca enviado y no re-alerta).
- Vida de la sobra = 3 días se queda (cocinada hoy → avisa el día 2).
- Eliminar el placeholder `meses=0` al limpiar `presentacion.alerta_alimento`.
- Tests: frigo a 1 día avisa; a 2 días NO; caducado avisa una vez.

**2. "Ha caducado"** (aviso posterior, si el de "1 día" no surtió efecto):
- **No autoborra** (invariante duro): sugiere el comando que ya existe —
  "⚠️ {nombre} en el frigo ha caducado. Si quieres, dime 'quita {nombre}' y lo elimino."
  Reutiliza el flujo `quitar` (ya confirma); no hace falta maquinaria nueva.
- Nueva columna `alimentos.alerta_caducado_enviada INTEGER NOT NULL DEFAULT 0` (migración como
  las anteriores en `db.init_db`). Es DISTINTA de `alerta_7dias_enviada`.
- `fechas.alimento_caducado(fecha_cad, hoy) -> bool` = `dias_hasta(fecha_cad, hoy) < 0`.
- Tests: caduca mañana → solo aviso "1 día"; caducado ayer con flag 0 → aviso + sugerencia de
  `quitar`, marca el flag, no se repite al día siguiente.

## Backlog técnico frigo (deuda, no bloqueante)

Hallazgos de una revisión transversal (2026-06-15). Ninguno urgente; ordenar por cuándo
convenga tocar esos ficheros.

1. **Parseo `DD/MM`** en `handlers._parsear_fecha_corta`: el año se elige comparando solo el
   MES, no la fecha completa → meter "10/06" un 15/06 (mismo mes, día pasado) nace caducado.
   Arreglo: construir con el año actual y, si `< hoy`, sumar un año (fecha completa, no el mes).
2. **`date.today()` no usa `Europe/Madrid`** en `scheduler.enviar_alertas`. Inocuo hoy (alertas
   a las 11:00 Madrid caen el mismo día en UTC); si la hora se mueve a la madrugada, desfasa los
   avisos un día. Calcular `hoy` con `datetime.now(_MADRID).date()`.
3. **"caduca en 0 día/s"** en `presentacion.alerta_alimento`: con `dias_restantes == 0` dice
   "0 día/s" en vez de "hoy".
4. **Columna mal nombrada:** `alerta_7dias_enviada` también gobierna el aviso de frigo a 1 día.
   Renombrar a `alerta_enviada` (migración + `RENAME COLUMN`, como con `fecha_congelacion`).
5. **`despensa` solo a medias en la presentación:** `_nombre_lugar` ya la mapea ("la despensa"),
   pero `linea_alimento` solo ramifica `frigo` vs "lo demás" (lenguaje de congelador) → un item
   `despensa` saldría como "congelado". No bloqueante (nadie usa despensa aún); si se activa,
   `linea_alimento` necesita una tercera rama.
6. **Asunciones de producto sin confirmar:** "sobra" asume cocinada hoy (`+3 días`); si es de
   ayer el margen real es 2. Y si el usuario abandona el flujo "¿caducidad? (envasado)", el
   item nunca se guarda (timeout 10 min); la sobra, en cambio, se guarda directa.

## Otros pendientes

- **[NUEVA FEATURE] Añadir varios alimentos de golpe:** schema de `anadir_alimento` en `llm.py`
  → array de items (como `quitar`); `handlers.py` itera y confirma/pide fechas de todos a la
  vez. Resuelve "añade 250 gr de pollo y hamburguesas".
- **[NUEVA FEATURE] Notas de voz (audio):** transcripción con Whisper sin escribir a disco
  (`io.BytesIO`), aislando la llamada síncrona con `asyncio.to_thread`. Plan en
  `docs/desafios/audio_whisper.md`.
- **Eval 2.5 (opcional):** construir el provider Python que llame al `analizar_mensaje` real
  (tool calling) y re-medir contra `evals/frases.csv` (48 frases). Baseline viejo: 38/48; 4 de
  los 10 fallos eran el bug estructural ya arreglado. Trabajo no trivial (la salida varía por
  tool); decidir si renta frente a la cobertura ya dada por los tests de regresión.
- **`OPENAI_API_KEY` permisos:** si es "Read only", las llamadas al LLM fallarían — verificar
  que es "Write"/"All" cuando se pueda.
