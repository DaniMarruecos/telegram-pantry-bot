# Desafío: un guard que impide cerrar sesión a medias (2026-06-18)

## El problema

Patrón observado por Dani: tras escribir código + tests y verlos en verde, la sesión **para
y declara "hecho"** sin correr el resto del cierre de `AGENTS.md` §4 (reviewer → `history.md`
→ commit). Pasó en la sesión de `anadir_alimento` multi-item: tests verdes, mensaje de
"implementación completa", y ahí me quedé; Dani tuvo que recordar "¿ha pasado el reviewer?".

La causa no es solo despiste. Es **estructural**: el hook `PostToolUse` (`run_tests.py`) da
una señal verde **automática** al pasar los tests. Esa señal funciona como falsa meta —"verde
= terminado"—. Nada equivalente empuja hacia los pasos restantes del cierre, que viven en
`AGENTS.md` §4 como una lista que hay que *acordarse* de ejecutar. Bajo contexto degradado
(sesión larga, compactada, cambio de modelo a mitad) me agarro a la señal local.

Y lo importante: **una promesa en el chat no sobrevive a la sesión** (`CLAUDE.md`: "el estado
vive en disco, no en el chat"). La próxima sesión arranca en frío. El arreglo tenía que vivir
en el andamiaje, no en una buena intención.

## La decisión

Un hook `Stop` (`scripts/cierre_guard.py`) que es al cierre lo que `run_tests.py` es a los
tests: convierte "acuérdate de §4" en "el harness lo comprueba". Es una **puerta dura**
(exit 2), coherente con cómo Dani entiende el andamiaje ("si es un andamiaje duro...").

**El problema de diseño real era el ruido.** Un hook `Stop` se dispara en *cada* turno. Si
bloqueara con "hay cambios sin commitear", saltaría a mitad de cualquier conversación normal
—inaceptable—. La clave: **se ancla en código STAGED** (`git add` de `src/` o `tests/`), no en
el árbol sucio. Stagear es un acto deliberado que significa "voy a commitear ya". Mientras
desarrollo y converso con Dani, no hay nada staged y el guard calla. Solo en el umbral del
commit exige las piezas del cierre:

- `progress/reviews/review_*.md` staged (el reviewer corrió y persistí su dictamen),
- `progress/history.md` staged (resumen de la feature),
- `progress/current.md` staged (foto viva actualizada),
- y, si todo eso está, el **commit** en sí (staged-sin-commitear también bloquea).

Al commitear, el stage se vacía y el guard deja pasar.

## Detalles que no debes "limpiar" sin entender

- **Respeta `stop_hook_active`.** Si el evento ya viene de un bloqueo de este hook, deja pasar
  (exit 0). Un aviso duro basta; sin esto, un cierre que no puedo satisfacer en un turno
  generaría un lockup. El coste: si ignoro el aviso, no reincide en el mismo turno — asumido.
- **Solo `src/` y `tests/` `.py`.** Commits de solo-harness o solo-docs no arrastran el punto
  ciego autor-código que motiva al reviewer (§5), así que no exigen su gate. El alcance es
  deliberado, no un olvido.
- **Mensajes en ASCII** (`seccion 4`, no `§4`) para evitar mojibake al imprimir a stderr en la
  consola de Windows (mismo criterio que `run_tests.py`).
- **Nunca bloquea por un fallo propio.** Cualquier excepción (git ausente, stdin raro) →
  exit 0. Un guard roto no debe paralizar la sesión.

## Por qué no resuelve el 100%

No atrapa el caso "paré *antes* de stagear nada" (p. ej. declaré hecho con el árbol sucio sin
`git add`). Mecanizar eso sin ruido es inviable: "código sucio" es indistinguible de "trabajo
en curso, espero a Dani". El guard cubre el tramo de mayor riesgo y mejor señal —del `git add`
al commit—. El resto lo cubre que ahora §4 lo referencia explícitamente y que entiendo el
fallo.
