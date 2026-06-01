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
| `presentacion.py` | Datos → texto español para el usuario |
| `handlers.py` | Lectura (consultar) + escritura (añadir/quitar) con flujos multi-turno |
| `dispatcher.py` | Entrada del bot, aislado de Telegram: flujo activo → continuar; si no → LLM |
| `estado.py` | `GestorEstado`: estado conversacional en memoria, thread-safe, timeout 10 min |

**Tests:** 130 verdes. **Último commit:** `e265b33`.

## Decisiones relevantes

- `alimentos` tiene columna `ubicacion` (DEFAULT 'congelador') para crecer a frigo/despensa.
- La caducidad de alimentos no se almacena: se calcula en runtime con `fechas.py`.
- El dispatcher es puro (sin Telegram). La integración con Telegram es la Fase 3.
- LLM stubbeado en tests: nunca se llaman APIs reales.
- Python real: lanzador `py` (3.14.3). Tests a mano: `.venv\Scripts\python.exe -m pytest -q`.

## Siguiente paso: Fase 3

**`src/bot.py`** (integración Telegram) y **`src/scheduler.py`** (alertas diarias).

`bot.py`:
- Leer token y chat_id desde `.env` (python-dotenv).
- Filtro silencioso: ignorar cualquier mensaje que no venga del `chat_id` autorizado.
- Handler único: recibe texto → llama `dispatcher.procesar_mensaje` → envía respuesta.
- Polling con `python-telegram-bot` v21.

`scheduler.py`:
- APScheduler: job diario a la hora de `config["hora_alertas"]` (default 11:00).
- Reutiliza `fechas.toca_alerta_comida` y `fechas.toca_alerta_medicamento`.
- Marca alertas enviadas en BD (`marcar_alerta_alimento` / `marcar_alerta_medicamento`).

Necesita: token de bot Telegram, chat_id real, y OPENAI_API_KEY del usuario.
