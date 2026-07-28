# APP-Casita

Bot de Telegram que gestiona el congelador, el frigorífico y el botiquín de una casa
mediante conversación en lenguaje natural. Sin comandos que aprender, sin app que instalar:
se escribe al bot como se le escribiría a una persona.

En producción 24/7 desde junio de 2026, usado a diario por dos personas.

```
Tú:  ¿hay pollo?
Bot: Sí:
     · Pollo (2 filetes) — congelado 12/04, 1 mes restante estimado

Tú:  añade ibuprofeno 600, 2 cajas
Bot: Ibuprofeno 600mg: alivia el dolor, reduce fiebre e inflamación. ¿Correcto?
Tú:  sí
Bot: ¿Cuándo caduca? (ej: 08/2027)
Tú:  08/2027
Bot: Añadido: 2 cajas de Ibuprofeno 600mg, caduca 31/08/2027. ✓

Tú:  me duele la cabeza
Bot: Sí:
     · Ibuprofeno 600mg (2 cajas) — caduca 31/08/2027
     · Paracetamol 1g (1 caja) — caduca 31/03/2026 ⚠️ caducado
```

Además envía alertas proactivas: avisa 7 días antes de que caduque un alimento y el mismo
día que caduca un medicamento — una sola vez por item, sin spam.

---

## Decisión de diseño central: el control nunca está en el modelo

El LLM hace **una sola cosa**: interpretar el mensaje. No ejecuta, no decide y no borra.

```
Telegram → polling → ¿chat autorizado? ── no → ignorar en silencio
                            │ sí
                     ¿flujo activo? ── sí → continuar flujo (estado en memoria)
                            │ no
                     LLM: analizar_mensaje()      ← única llamada a la API
                            │  (tool calling strict)
                     dispatcher → handler → SQLite
                            │
                     respuesta al grupo
```

`analizar_mensaje` usa **tool calling con `strict: true`**: el modelo elige una intención
(un *tool* por intención) y extrae sus parámetros en una única llamada, con la forma del
JSON garantizada por la API en vez de por un parseo defensivo.

Esto cierra clases enteras de bug por construcción. Ejemplo real del proyecto: la ubicación
("congelador", "frigo", "despensa") es un campo `enum` propio, separado del texto de
búsqueda. Sin esa separación, *"¿qué queda en el congelador?"* acaba buscando un alimento
llamado "congelador".

**Invariante duro:** si el LLM falla o devuelve algo inválido se lanza `LLMError` y el bot
responde *"sistema caído, vuelve a intentarlo"*. Nunca inventa una respuesta ni intenta
funcionar sin LLM. Toda la superficie de la API vive en un único módulo (`src/llm.py`),
inyectado como dependencia.

Otros invariantes que el código sostiene:

- **Nunca borra sin confirmación explícita**, y **nunca borra nada de forma automática** —
  ni siquiera items caducados. Un caducado se marca en la consulta y se sugiere quitarlo.
- **Solo responde al `chat_id` autorizado.** Cualquier otro chat se ignora sin responder.
- **Un dato ausente es ausente.** Si no se conoce la caducidad y el LLM no sabe estimarla,
  el item se guarda sin fecha y el bot lo dice, en vez de inventar una.

---

## Stack

| Pieza | Elección | Por qué |
|---|---|---|
| Lenguaje | Python 3.12 | |
| Mensajería | `python-telegram-bot` v21, modo *polling* | Sin necesidad de HTTPS ni webhook: corre en cualquier entorno |
| LLM | OpenAI, Responses API + tool calling `strict` | Forma del JSON garantizada por la API. Coste real: <0,50 €/mes |
| Scheduler | APScheduler v3 (hilo en el mismo proceso) | Alertas diarias sin infra extra |
| Persistencia | SQLite sobre volumen persistente | Suficiente y sin operación para 2 usuarios |
| Despliegue | Docker | |

Caché de caducidades: cuando el LLM estima por primera vez cuánto dura congelada una
categoría nueva ("pescado" → 6 meses), el resultado se guarda en la tabla `reglas_caducidad`
y se reutiliza. El coste por categoría se paga una sola vez.

---

## Verificación

**234 tests, todos deterministas.** El LLM está stubbeado en la totalidad de la suite:
los tests nunca hacen una llamada real a la API, así que la suite es reproducible, gratis
y rápida (~1,4 s completa).

```bash
python -m pytest -q     # 234 passed
ruff check src tests scripts
```

El repositorio lleva sus propias puertas automáticas, no documentación de buenas intenciones:

- **Al editar un `.py`** — un hook corre lint + tests automáticamente.
- **Antes de un `push`** — un hook `pre-push` aborta si tests o lint están en rojo.
- **Antes de cada commit** — un subagente revisor audita el diff en frío. Escribir código y
  revisarlo en la misma sesión es un punto ciego; el revisor no ha visto cómo se escribió.
  Las revisiones quedan versionadas en [`progress/reviews/`](progress/reviews/).

---

## Estructura

```
src/
  bot.py            arranque, polling y servidor de health
  dispatcher.py     enruta intención → handler; gestiona flujos multi-turno
  handlers.py       lógica de cada intención (añadir/consultar/quitar)
  llm.py            única puerta a la API del LLM (tool calling strict)
  db.py             acceso a SQLite
  estado.py         estado conversacional en memoria, por usuario
  fechas.py         parseo y formato de fechas en español
  presentacion.py   formato de las respuestas
  scheduler.py      job diario de alertas de caducidad

producto.md         qué hace y para quién
tecnico.md          stack, arquitectura, flujos y esquema de BD (manda sobre producto.md)
docs/desafios/      rationale de decisiones no obvias, con fecha
```

`producto.md` y `tecnico.md` se escribieron **antes** que el código y se mantienen
reconciliados con él.

---

## Ejecutar en local

```bash
git clone https://github.com/DaniMarruecos/telegram-pantry-bot.git
cd telegram-pantry-bot
python -m venv .venv && .venv/Scripts/activate   # Linux/macOS: source .venv/bin/activate
pip install -r requirements.txt

cp .env.example .env    # rellena TELEGRAM_TOKEN, OPENAI_API_KEY y CHAT_ID
python -m src.bot
```

Necesitas un bot de Telegram creado con [@BotFather](https://t.me/botfather) y el `chat_id`
del grupo donde vivirá. Todas las variables están documentadas en
[`.env.example`](.env.example).

> Los secretos viven **solo** en `.env` (ignorado por git) o en variables de entorno del SO.
> Ningún token aparece jamás como valor literal en el código, la config o los commits.

Con Docker:

```bash
docker build -t app-casita .
docker run --env-file .env -v casita-data:/data -e DB_PATH=/data/casita.db app-casita
```

---

## Estado

Funcionalmente completo y en uso real. Registro de decisiones y trabajo pendiente en
[`progress/current.md`](progress/current.md).

## Licencia

[MIT](LICENSE)
