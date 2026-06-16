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
  curso, plan en 3-5 bullets, decisiones y bloqueos. **"Trabajar" incluye infra, deploy,
  scripts, config y llamadas MCP — no solo editar `.py`.** Si cambia el repo o el
  despliegue, es trabajo y se anota según pasa.
- Al cerrar una feature, **actualiza** `progress/current.md` (qué existe ahora, qué viene
  a continuación) y añade el resumen al final de `progress/history.md` (append-only).
- **Nunca vacíes `current.md`.** Contiene el estado vivo del proyecto; vaciarlo es
  destruir lo que la siguiente sesión necesita para arrancar sin leer código.
- El estado vive en disco, no en el chat **ni en `TodoWrite`** (ambos efímeros: mueren
  con la sesión). Tener algo en `TodoWrite` NO es haberlo documentado; si no está en
  `current.md`, no existe para la próxima sesión. Una sesión nueva debe poder retomar
  leyendo `CLAUDE.md` + `AGENTS.md` + `progress/current.md`, sin que el usuario
  re-explique nada.

## Invariantes duros (no negociables — salen de `tecnico.md`)

- ❌ **Nunca borres ni edites un item sin confirmación explícita del usuario.** "Sí",
  "dale", "ok", "confirmo" valen como confirmación.
- ❌ **El bot nunca borra nada automáticamente.** Ni items caducados.
- ✅ **LLM caído → el bot responde "sistema caído, vuelve a intentarlo".** Nunca inventa
  ni intenta funcionar sin LLM.
- ✅ **Solo responde al `chat_id` autorizado.** Cualquier otro chat se ignora en silencio.
- ✅ **Toda escritura de código va con su test** (ver `docs/verification.md`). Los tests
  stubean el LLM: nunca hacen llamadas reales a la API.

## Seguridad de secretos (no negociable)

- ❌ **Un secreto (token, key, password) nunca se materializa como valor literal.**
  Vive solo en `.env` (gitignored) o en variables de entorno del SO; todo lo demás
  —config, código, comandos, output— lo referencia por NOMBRE (`${VAR}`), nunca por
  valor. Setearlo lo hace el humano en su terminal; el agente nunca ve el valor. Si por
  error se materializa en claro (fichero, log, chat, commit), queda comprometido → rotar.

## Verificación

Hay un hook que corre lint (ruff) + tests automáticamente cuando editas un `.py`. No tienes
que pedir permiso para testear: ya pasa solo. Si salen en rojo, te enteras y lo arreglas
antes de seguir. No declares nada "hecho" con tests en rojo.

Para correr a mano: `.venv\Scripts\python.exe -m pytest -q`

## Subagentes

Trabajas como un único agente para implementar; el codebase cabe en contexto. La **única**
excepción es el subagente `reviewer`: en el cierre de sesión, antes de commitear, lo lanzas
para que audite el diff en frío (ver `AGENTS.md` §4 y §5). Es obligatorio, no opcional —
resuelve el punto ciego de escribir código y tests en la misma sesión.

**No** montes el resto de la estructura líder/implementador todavía. El criterio para
añadirla son los tripwires de `AGENTS.md` §5. Mientras no salte uno, si una tarea puntual es
muy ruidosa puedes lanzar un subagente bajo demanda, pero no montes estructura permanente.
