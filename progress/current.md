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

**Tests:** 146 verdes. **Último cierre:** endurecimiento del harness (el lanzador persiste el review del subagente; reviews versionados; tripwire de `history.md`). Antes: 2 bugs post-Fase 3 corregidos.

## Interfaces clave (para no tener que abrir src/)

```python
# dispatcher.py
procesar_mensaje(mensaje: str, user_id: int, conn, cliente_llm, hoy: date | None = None, *, estado: GestorEstado | None = None) -> str

# scheduler.py
recopilar_alertas(conn, hoy: date) -> list[tuple[str, int, str]]  # (texto, id, "alimento"|"medicamento")
arrancar_scheduler(app: Application, conn) -> None

# db.py — funciones más usadas
conectar(path: str) -> sqlite3.Connection
init_db(conn) -> None
add_alimento(conn, nombre, fecha_congelacion, *, cantidad=1, unidad=None, categoria=None, ubicacion="congelador") -> int
add_medicamento(conn, nombre, fecha_caducidad, fecha_compra, *, cantidad=1, dosis=None) -> int
get_alimentos(conn, nombre: str | None = None) -> list[dict]
get_medicamentos(conn, sintoma: str | None = None) -> list[dict]
set_regla(conn, categoria: str, meses: int) -> None
get_meses_regla(conn, categoria: str) -> int | None
alimentos_pendientes_alerta(conn) -> list[dict]
medicamentos_pendientes_alerta(conn) -> list[dict]
marcar_alerta_alimento(conn, id_: int) -> None
marcar_alerta_medicamento(conn, id_: int) -> None
get_config(conn, clave: str) -> str | None
set_config(conn, clave: str, valor: str) -> None

# llm.py
crear_cliente() -> ClienteLLM
ClienteLLM.analizar_mensaje(mensaje: str) -> dict  # lanza LLMError si falla
ClienteLLM.consultar_medicamento(nombre: str) -> dict  # lanza LLMError si falla

# estado.py
GestorEstado.get(user_id: int) -> dict | None          # None si no hay flujo activo
GestorEstado.set(user_id, flujo: str, paso: int, datos: dict) -> None
GestorEstado.limpiar(user_id: int) -> None
```

## Decisiones relevantes

- `alimentos` tiene columna `ubicacion` (DEFAULT 'congelador') para crecer a frigo/despensa.
- La caducidad de alimentos no se almacena: se calcula en runtime con `fechas.py`.
- `bot.py` usa `filters.Chat(chat_ids=[chat_id])` para filtrar en capa de Application,
  más defensa en profundidad dentro de `_handle_message`. Ambas capas testadas.
- El scheduler se registra en la `JobQueue` de python-telegram-bot (APScheduler interno).
  `recopilar_alertas` es síncrona y se testa sin Telegram.
- Zona horaria del scheduler: `Europe/Madrid` (ZoneInfo, built-in Python 3.9+).
- Configuración de arranque en `.env` (ver `.env.example`): `TELEGRAM_TOKEN`, `CHAT_ID`, `OPENAI_API_KEY`.
- LLM stubbeado en tests: nunca se llaman APIs reales.
- Python real: lanzador `py` (3.14.3). Tests a mano: `.venv\Scripts\python.exe -m pytest -q`.


## Siguiente paso: Fase 4 — despliegue en JustRunMy.App

**Investigación de plataforma (2026-06-01, web oficial justrunmy.app):**
- Despliega por: Git push, imagen Docker, push a su registry, o **subir un .zip**
  (auto-detecta Python y construye la imagen — la vía más simple, sin Git ni Docker).
- Variables de entorno y **comando de arranque** se configuran en su **panel web**, no en
  fichero → un `Procfile` puede no hacer falta; basta `requirements.txt` + comando en panel.
- Plan gratis: 0.15 vCPU, 0.25 GB RAM, 0.3 GB disco, "always-on" (sin dormir).
- ⚠️ **RIESGO ABIERTO (bloquea el diseño):** la plataforma está orientada a apps web con
  **puerto HTTP expuesto**. El bot usa **polling** (no abre puerto). Si la plataforma hace
  health-check contra el puerto, puede matar el proceso. SIN CONFIRMAR. Hay que verificarlo
  antes de elegir artefacto: si exige puerto, añadir un mini-servidor HTTP de salud (un hilo
  que responda 200) junto al polling. No improvisar (AGENTS.md §3).

**Estado de artefactos:** `requirements.txt` y `.env.example` ya existen (claves:
`TELEGRAM_TOKEN`, `CHAT_ID`, `OPENAI_API_KEY`). `openai` está en requirements pero no en el
venv local (irrelevante para tests, necesario en prod).

**Tareas pendientes:**
- Resolver el riesgo del puerto (verificar comportamiento de la plataforma o probar deploy).
- Logging de producción: nivel configurable vía env var `LOG_LEVEL` (toca `bot.py` → es
  feature con test + cierre por reviewer). Trabajo seguro y agnóstico de plataforma.
- `chat_id`: averiguarlo una vez (p. ej. vía `@userinfobot` o getUpdates) y ponerlo en
  `CHAT_ID` del `.env`. Decidido: hardcodear, no montar `/start` (cero código nuevo).
- Smoke test manual: mensaje desde el grupo, verificar respuesta del bot.
