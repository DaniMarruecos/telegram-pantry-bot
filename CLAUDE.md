# Instrucciones para Claude — APP-Casita

> Este archivo se carga automáticamente al inicio de cada sesión. Es la ley del harness.

## Qué es esto

Bot de Telegram (Python) para gestionar congelador + botiquín de una familia de 2 personas.
La especificación vive en `producto.md` (qué) y `tecnico.md` (cómo). **Si hay conflicto,
manda `tecnico.md`.**

## Protocolo de arranque (haz esto al recibir la primera tarea de la sesión)

1. Lee `AGENTS.md` — es el mapa: te dice qué leer y *cuándo*. No leas todo de golpe.
2. Lee `progress/current.md` — en qué estado quedó la última sesión.
3. Si vas a tocar código, lee la fila correspondiente del mapa de `AGENTS.md` antes.

No esperes a que el usuario te diga "mira este archivo". El mapa ya te lo dice.

## Protocolo de escritura (no esperes a que te digan "deja esto escrito")

- **Mientras trabajas, no al final**, vas anotando en `progress/current.md`: feature en
  curso, plan en 3-5 bullets, decisiones y bloqueos.
- Al cerrar una feature, **actualiza** `progress/current.md` (qué existe ahora, qué viene
  a continuación) y añade el resumen al final de `progress/history.md` (append-only).
- **Nunca vacíes `current.md`.** Contiene el estado vivo del proyecto; vaciarlo es
  destruir lo que la siguiente sesión necesita para arrancar sin leer código.
- El estado vive en disco, no en el chat. Una sesión nueva debe poder retomar leyendo
  `CLAUDE.md` + `AGENTS.md` + `progress/current.md`, sin tocar `src/` ni `tests/` hasta
  que la tarea concreta lo requiera.

## Invariantes duros (no negociables — salen de `tecnico.md`)

- ❌ **Nunca borres ni edites un item sin confirmación explícita del usuario.** "Sí",
  "dale", "ok", "confirmo" valen como confirmación.
- ❌ **El bot nunca borra nada automáticamente.** Ni items caducados.
- ✅ **LLM caído → el bot responde "sistema caído, vuelve a intentarlo".** Nunca inventa
  ni intenta funcionar sin LLM.
- ✅ **Solo responde al `chat_id` autorizado.** Cualquier otro chat se ignora en silencio.
- ✅ **Toda escritura de código va con su test** (ver `docs/verification.md`). Los tests
  stubean el LLM: nunca hacen llamadas reales a la API.

## Verificación

Hay un hook que corre los tests automáticamente cuando editas un `.py`. No tienes que
pedir permiso para testear: ya pasa solo. Si salen en rojo, te enteras y lo arreglas
antes de seguir. No declares nada "hecho" con tests en rojo.

Para correr a mano: `.venv\Scripts\python.exe -m pytest -q`

## Escalado a subagentes

Hoy trabajas como un único agente; el codebase cabe en contexto. **No** uses la estructura
líder/implementador/revisor todavía. El criterio para añadirla está escrito en
`AGENTS.md` § "Cuándo escalar a subagentes". Mientras no salte un tripwire, si una tarea
puntual es muy ruidosa puedes lanzar un subagente bajo demanda, pero no montes estructura
permanente.
