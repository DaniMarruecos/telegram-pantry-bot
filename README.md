# telegram-pantry-bot

[![tests](https://github.com/DaniMarruecos/telegram-pantry-bot/actions/workflows/tests.yml/badge.svg)](https://github.com/DaniMarruecos/telegram-pantry-bot/actions/workflows/tests.yml)
[![license](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)

Bot de Telegram que gestiona el congelador, el frigorífico, la despensa y el botiquín de una
casa mediante conversación en lenguaje natural. Sin comandos que aprender, sin app que
instalar: se le escribe como se le escribiría a una persona.

Desplegado en un contenedor propio y en uso doméstico real (última verificación de servicio:
junio de 2026).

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
(`congelador`/`frigo`/`despensa`) es un campo `enum` propio, separado del texto de búsqueda.
Sin esa separación, *"¿qué queda en el congelador?"* acaba buscando un alimento llamado
"congelador" — que es exactamente el bug que provocó el refactor.

**Invariante duro:** si el LLM falla o devuelve algo inválido se lanza `LLMError` y el bot
responde *"sistema caído, vuelve a intentarlo"*. Nunca inventa una respuesta ni intenta
funcionar sin LLM. Toda la superficie de la API vive en un único módulo
([`src/llm.py`](src/llm.py)), inyectado como dependencia.

Otros invariantes que el código sostiene:

- **Nunca borra sin confirmación explícita**, y **nunca borra nada de forma automática** —
  ni siquiera items caducados. Un caducado se marca en la consulta y se sugiere quitarlo.
- **Solo responde al `chat_id` autorizado.** Cualquier otro chat se ignora sin responder.
- **Un dato ausente es ausente.** Si no se conoce la caducidad y el LLM no sabe estimarla,
  el item se guarda sin fecha y el bot lo dice, en vez de inventar una.

---

## Alertas de caducidad

Un job diario revisa el inventario. Cada alerta se envía **una sola vez** (flags en BD), y
el bot nunca borra nada por su cuenta:

| Qué | Cuándo avisa | Cómo se calcula la caducidad |
|---|---|---|
| Congelador | quedan **≤ 7 días** | No se almacena: se estima en runtime como `fecha_entrada + meses` de la categoría. Sin regla para esa categoría, no hay alerta |
| Frigorífico | queda **≤ 1 día** | Fecha conocida, guardada al añadir (para sobras, `fecha_entrada + 3 días`) |
| Ya caducado | al pasarse la fecha | Alerta aparte; sugiere quitarlo, no lo borra |
| Medicamentos | el **mismo día** que caducan | Mes/año indicado por el usuario, tratado como fin de mes |

El umbral del frigo es `≤ 1` y no `== 1` a propósito: así la alerta sobrevive a días en que
el bot no llegó a correr ([`fechas.py`](src/fechas.py)).

Caché de estimaciones: cuando el LLM calcula por primera vez cuánto dura congelada una
categoría nueva ("pescado" → 6 meses), el resultado se guarda en la tabla `reglas_caducidad`
y se reutiliza. El coste por categoría se paga una sola vez.

---

## Operación

- **Dead-man's switch:** el job diario hace ping a healthchecks.io **al terminar**. Si el
  ping deja de llegar, avisa por email de que el bot está caído. Va al final a propósito:
  solo pinguea si el job entero corrió, y un ping fallido nunca tumba el envío de alertas.
- **Backup mensual automático:** la BD se envía como documento al propio grupo de Telegram.
  Usa la API de backup de SQLite (`Connection.backup`) en vez de copiar el fichero a pelo,
  que con la conexión abierta puede dar una copia corrupta. Restaurar = descargar el fichero
  y apuntarle `DB_PATH`. Cero infraestructura extra.
- **Health endpoint:** servidor HTTP mínimo en un hilo daemon, para plataformas que
  autoparan un contenedor sin tráfico.

---

## Verificación

**234 tests, todos deterministas.** El LLM está stubbeado en la totalidad de la suite: los
tests nunca hacen una llamada real a la API, así que la suite es reproducible, gratis y
rápida (~1 s completa). CI lo corre sin ninguna clave configurada — si algún día un test
necesitara una API key real, sería la señal de que el invariante se ha roto.

```bash
pytest -q                        # 234 passed
ruff check src tests scripts
```

**Evaluación del clasificador** ([`evals/`](evals/)) — aparte de los tests. Los tests
verifican el código; el eval mide la **calidad del LLM** clasificando 48 frases reales en
español contra la intención esperada, con [promptfoo](https://promptfoo.dev):

```bash
npx promptfoo@latest eval -c evals/promptfooconfig.yaml --env-file .env
```

A diferencia de la suite de tests, este eval **sí** llama a la API real (céntimos por
ejecución). Existe porque un clasificador de intenciones no se valida con asserts: se mide.

---

## Cómo está construido el repositorio

Además del código, el repo incluye el andamiaje con el que se construyó — es deliberado:

- [`producto.md`](producto.md) y [`tecnico.md`](tecnico.md): la especificación, escrita
  **antes** que el código y mantenida reconciliada con él. Ante conflicto, manda `tecnico.md`.
- [`docs/desafios/`](docs/desafios/): el *rationale* de decisiones no obvias, con fecha —
  por qué se descartó algo, no solo qué se eligió.
- [`progress/reviews/`](progress/reviews/): auditorías de código en frío, una por cambio.
  Escribir código y revisarlo en la misma sesión es un punto ciego; el revisor no ha visto
  cómo se escribió.
- Puertas automáticas, no documentación de buenas intenciones: lint + tests al editar un
  `.py`, hook `pre-push` que aborta si algo está en rojo, y CI en cada push.
- `CLAUDE.md` / `AGENTS.md` / [`.claude/`](.claude/): las reglas e invariantes que sigue
  cualquier agente que trabaje en este repo, y el mapa de qué leer y cuándo.

---

## Ejecutar en local

```bash
git clone https://github.com/DaniMarruecos/telegram-pantry-bot.git
cd telegram-pantry-bot
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt

cp .env.example .env    # rellena TELEGRAM_TOKEN, OPENAI_API_KEY y CHAT_ID
python -m src.bot
```

Necesitas un bot creado con [@BotFather](https://t.me/botfather) y el `chat_id` del grupo
donde vivirá. Todas las variables están documentadas en [`.env.example`](.env.example).

> Los secretos viven **solo** en `.env` (ignorado por git) o en variables de entorno del SO.
> Ningún token aparece jamás como valor literal en el código, la config o los commits.

## Stack

Python 3.12 · [python-telegram-bot](https://python-telegram-bot.org) v21 en modo *polling*
(sin necesidad de HTTPS ni webhook) · OpenAI Responses API con tool calling `strict`
(coste estimado <0,50 €/mes) · SQLite sobre volumen persistente · alertas con la `JobQueue`
de python-telegram-bot (APScheduler por debajo), zona horaria `Europe/Madrid` · Docker.

## Licencia

[MIT](LICENSE)
