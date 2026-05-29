# Convenciones de código

> Léelo antes de escribir código. Mantenlo corto: si una convención no se respeta sola,
> conviértela en test o en hook.

## Lenguaje y estilo
- Python 3.12+ (la máquina tiene 3.14). Sigue PEP 8.
- Nombres y comentarios en español, coherentes con `producto.md`/`tecnico.md`.
- Funciones pequeñas y puras donde se pueda, sobre todo la lógica de fechas.

## Estructura de ficheros (cuando exista `src/`)
- `src/bot.py` — arranque, polling, handler principal, filtro de `chat_id`.
- `src/db.py` — acceso a SQLite. Una función por operación, nada de SQL suelto por ahí.
- `src/llm.py` — única puerta al LLM. **Todo lo que llame a la API pasa por aquí**, para
  poder stubearlo entero en tests.
- `src/fechas.py` — lógica de caducidad/estimación/alertas. Pura y determinista.
- `src/scheduler.py` — job diario de alertas (APScheduler).

## Errores
- LLM caído → mensaje "sistema caído, vuelve a intentarlo". Nunca seguir sin LLM.
- Nada de `print()` para logging; usa `logging`.

## Pensando en el crecimiento (frigo, despensa…)
- No hardcodees "congelador". Frigo y congelador comparten casi todo (comida con caducidad
  + ubicación). Prefiere un campo `ubicacion`/`dominio` a tablas separadas por sitio:
  añadir despensa debe ser **dato**, no reescritura de esquema.
- Pero no caigas en el extremo opuesto: medicinas tienen campos propios (`dosis`,
  `para_que_sirve`) y merecen su tabla. No fuerces una "tabla universal".
