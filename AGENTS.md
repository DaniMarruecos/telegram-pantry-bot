# AGENTS.md — Mapa de navegación

> Punto de entrada para cualquier agente que trabaje aquí. **No es una biblia: es un mapa.**
> Lee solo lo que necesites cuando lo necesites (divulgación progresiva).

## 1. Antes de empezar (siempre)

1. Lee `progress/current.md` — estado vivo del proyecto: qué existe y qué viene.
2. Si vas a tocar código, lee la fila relevante del mapa (§2) antes de escribir.

## 2. Mapa del repositorio

| Archivo / carpeta       | Qué contiene                                          | Cuándo leerlo |
|-------------------------|-------------------------------------------------------|---------------|
| `producto.md`           | Qué hace el bot y para quién (visión, funcionalidades) | Para entender el porqué de una feature |
| `tecnico.md`            | Stack, arquitectura, flujos, esquema de BD. **Manda.** | Antes de implementar cualquier cosa |
| `progress/current.md`   | Foto viva: qué hay construido, qué viene. Actualízalo al cerrar; nunca lo vacíes. | Siempre, al empezar |
| `progress/history.md`   | Bitácora append-only de sesiones pasadas              | Solo si necesitas contexto histórico concreto |
| `docs/conventions.md`   | Estilo, nombres, estructura de ficheros, errores      | Antes de escribir código |
| `docs/verification.md`  | Qué cuenta como "correcto" y cómo testear (LLM stub)  | Antes de declarar algo hecho |
| `tests/`                | Tests automáticos (deterministas, LLM stubbeado)      | Para verificar |
| `src/`                  | Código del bot (cuando exista)                        | Para implementar |

## 3. Reglas duras (no negociables)

Las de comportamiento están en `CLAUDE.md` (nunca borrar sin confirmar, LLM caído falla
limpio, etc.). Las de proceso:

- **Documenta en `progress/current.md` mientras trabajas**, no al final.
- **No declares nada hecho con tests en rojo.**
- **Si no sabes algo, búscalo en `tecnico.md`/`docs/`** antes de inventarlo.
- **Si una herramienta falla de forma inesperada, no improvises un workaround.** Anótalo
  como bloqueo en `progress/current.md` y para.

## 4. Cierre de sesión

1. Tests en verde (el hook lo verifica al editar; confírmalo a mano si hace falta).
2. Añade el resumen de la feature al final de `progress/history.md`.
3. **Actualiza** `progress/current.md`: qué existe ahora, qué viene, decisiones relevantes.
   No lo vacíes — es el único fichero que leerá la próxima sesión al arrancar.
4. Sin `print()` de debug, sin TODOs sin contexto, sin ficheros temporales.
5. **Stagea TODO** lo de la feature, incluidos los `progress/*` que acabas de tocar
   (`git add`), y **lanza el subagente `reviewer`** (ver §5). Audita el `git diff --staged`
   en frío. Si devuelve `BLOQUEADO`, arregla lo que señale y vuelve a lanzarlo. **No
   commitees con un review en `BLOQUEADO`.** Es una puerta dura, no un consejo: el código que
   tú escribiste y testeaste comparte tus puntos ciegos; el reviewer arranca sin ellos.

## 5. Subagentes

Usamos **un** subagente, y solo uno: el **`reviewer`** (`.claude/agents/reviewer.md`).

**Por qué este sí.** El resto de la estructura líder/implementador resuelve el problema de
*profundidad* (llenar el contexto) o de *anchura* (más dominios), y ninguno de esos saltó
todavía. Pero el reviewer resuelve un problema distinto, que **sí** se dio: cuando una misma
sesión escribe el código *y* sus tests, ambos comparten el mismo punto ciego, los tests
pasan en verde y el bug llega igual. Ahí no falta contexto ni dominio: falta un par de ojos
**sin** el sesgo del autor. El reviewer arranca en frío y solo ve el diff. Por eso es
obligatorio en el cierre (§4), no opcional.

**El resto de subagentes sigue diferido.** No montes implementer ni estructura paralela hasta
que salte alguno de estos tripwires:

- Orientarte para una tarea típica te obliga a leer regularmente >5-6 ficheros antes de
  tocar código.
- Una sesión se queda sin contexto **antes** de terminar una feature.
- Quieres trabajar dos features en paralelo.
- Empiezas a dejar correr trabajo sin supervisarlo.

**Regla anti-teléfono-descompuesto:** cualquier subagente escribe su resultado en
`progress/<algo>_<x>.md` y devuelve solo la línea de referencia. El reviewer ya lo hace
(`progress/review_<feature>.md` + veredicto `APROBADO`/`BLOQUEADO`).
