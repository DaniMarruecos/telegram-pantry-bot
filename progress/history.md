# Bitácora (append-only)

> Resúmenes de sesiones cerradas. Lo más reciente abajo. No se reescribe lo anterior.

---

## 2026-05-29 — Montaje del harness

Se inicializó el repo y la base del harness (dosis adaptada al tamaño del proyecto):
`CLAUDE.md`, `AGENTS.md`, `progress/`, `docs/`, `tests/` con LLM stubbeado, y un hook
`PostToolUse` que corre pytest al editar `.py`. Sin subagentes (ver tripwire en
`AGENTS.md`). Pendiente: empezar a construir el bot.

---

## 2026-06-01 — `src/fechas.py` (lógica de caducidad)

Primera pieza de código del bot. Funciones puras y deterministas (el `hoy` se pasa como
argumento): `fin_de_mes`, `sumar_meses`, `caducidad_estimada`, `meses_transcurridos`,
`dias_hasta`, `toca_alerta_comida` (≤7 días), `toca_alerta_medicamento` (== hoy),
`medicamento_caducado` y `estado_alimento` (dataclass `EstadoAlimento`). 29 tests con
casos borde (febrero/bisiesto, 31→fin de mes corto, límite exacto de 7 días). Suite
total: 32 verdes. Se añadió `pytest.ini` (pythonpath) y `src/__init__.py`.

Decisión: `fechas.py` solo calcula; el texto en español ("congelado hace 3 meses") se
deja para la capa de presentación. Pendiente: `src/db.py` (esquema + ops, con campo
`ubicacion` pensando en frigo). Commit `4c1bf07`.

---

## 2026-06-01 — `src/db.py` (capa de SQLite)

Acceso a BD centralizado: `conectar` + `init_db` (crea las 4 tablas de `tecnico.md` §4 y
siembra `hora_alertas=11:00`, idempotente). CRUD + consultas para alimentos
(añadir/get/buscar difuso por nombre y categoría/listar/cambiar_cantidad/eliminar) y
medicamentos (añadir/get/buscar por síntoma vía `categorias` LIKE/cambiar/eliminar).
`reglas_caducidad` como caché (`get_meses_regla`/`set_regla` con upsert), `config`
(`get`/`set` con upsert) y setters de flags de alerta para el scheduler. 20 tests con
SQLite en memoria. Suite total: 52 verdes.

Decisión registrada: se añadió `ubicacion` (DEFAULT 'congelador') a `alimentos`, extensión
sobre `tecnico.md` §4 acordada para crecer a frigo/despensa. Caducidad de alimentos NO se
almacena. Pendiente: `src/llm.py` (puerta única al LLM, stubeable). Commit `b1cc0c7`.

---

## 2026-06-01 — `src/llm.py` (puerta única al LLM)

`ClienteLLM` envuelve el cliente OpenAI inyectado (único punto que toca la API, vía
`_completar_json`). Métodos: `clasificar_intencion` (normaliza intenciones desconocidas a
'no_entendido'), `inferir_categoria`, `estimar_meses` (None si el LLM no sabe → alimento
sin fecha) y `describir_medicamento`. `LLMError` para cualquier fallo de API o respuesta
inválida (invariante: el bot dirá "sistema caído", nunca inventa). `crear_cliente()` importa
openai dentro, así los tests no lo necesitan.

`conftest.py` ahora tiene dos dobles reutilizables: `fake_openai` (bajo nivel) y
`fake_cliente_llm` (alto nivel, para handlers futuros). El hook bloqueó al renombrar la
fixture vieja (`fake_llm`) — se actualizó `test_smoke.py`. 15 tests nuevos (incluye API
caída, no-JSON y respuesta vacía). Suite total: 67 verdes.

Pendiente: routing de intención + flujos conversacionales (estado en memoria por user_id).
Commit `0f86650`.

---

## 2026-06-01 — Fase 1: camino de lectura completo (presentacion + handlers + dispatcher)

`src/presentacion.py`: convierte filas de BD + EstadoAlimento en texto español para el
usuario (linea_alimento, linea_medicamento, respuesta_consultar_*, respuesta_no_entendido,
respuesta_sistema_caido). Solo formatea, no consulta la BD.

`src/handlers.py`: lógica de lectura — consultar_alimento (búsqueda difusa o lista
completa agrupada por categoría), consultar_medicamento (por síntoma), no_entendido.

`src/dispatcher.py`: punto de entrada del bot, aislado de Telegram. Contrato:
(mensaje, user_id, conn, cliente_llm, hoy) → str. Gestiona LLMError devolviendo
"sistema caído" (invariante duro). Los handlers de escritura quedan marcados como
"pronto" (Fase 2).

`analizar_mensaje` añadido a `ClienteLLM` y a `FakeClienteLLM`: un único call al LLM
que devuelve {intencion, entidad} para evitar dos llamadas por mensaje.

30 tests nuevos (presentacion: 16, handlers: 9, dispatcher: 5). Suite total: 97 verdes.
Pendiente: Fase 2 — gestor de estado conversacional + handlers de escritura.
