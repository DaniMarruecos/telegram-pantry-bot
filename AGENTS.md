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
| `docs/desafios/`        | Rationale no-obvio de desafíos de workflow ya resueltos (con fecha) | Solo si el desafío en curso tiene precedente ahí |
| `tests/`                | Tests automáticos (deterministas, LLM stubbeado)      | Para verificar |
| `src/`                  | Código del bot (cuando exista)                        | Para implementar |

## 3. Reglas duras (no negociables)

Las de comportamiento están en `CLAUDE.md` (nunca borrar sin confirmar, LLM caído falla
limpio, etc.). Las de proceso:

- **Documenta en `progress/current.md` mientras trabajas**, no al final.
- **No declares nada hecho con tests en rojo.**
- **Si no sabes algo, búscalo en `tecnico.md`/`docs/`** antes de inventarlo.
- **Si el desafío depende de "qué existe hoy"** (tooling, plataformas, IA, deploy):
  WebSearch antes de proponer — el entrenamiento caduca. Escala el esfuerzo al coste del
  error: barato y reversible, decides y sigues; caro o difícil de revertir, me enseñas
  alternativas + por qué no cada una, decido yo. Rationale no-obvio y duradero →
  `docs/desafios/<tema>.md` con fecha.
- **Si una herramienta falla de forma inesperada, no improvises un workaround.** Anótalo
  como bloqueo en `progress/current.md` y para.

## 4. Cierre de sesión

1. Tests en verde (el hook lo verifica al editar; confírmalo a mano si hace falta).
2. Añade el resumen de la feature al final de `progress/history.md`.
3. **Actualiza** `progress/current.md`: qué existe ahora, qué viene, decisiones relevantes.
   No lo vacíes — es el único fichero que leerá la próxima sesión al arrancar.
4. **Compacta `progress/current.md`**: antes de añadir lo nuevo, elimina cualquier contenido
   que sea inferable leyendo el código (firmas de funciones copiadas a mano, convenciones
   que están en `docs/`, cualquier cosa que `src/` ya responde por sí sola). Si una línea
   no aporta algo que un agente frío NO deduciría del código, fuera.
5. Sin `print()` de debug, sin TODOs sin contexto, sin ficheros temporales.
6. **Stagea TODO** lo de la feature, incluidos los `progress/*` que acabas de tocar
   (`git add`), y **lanza el subagente `reviewer`** (ver §5). Audita el `git diff --staged`
   en frío. El reviewer te devuelve el dictamen **como texto** (su runtime le impide escribir
   ficheros); **tú, el lanzador, lo persistes** en `progress/reviews/review_<feature>.md` antes de
   commitear, y stageas ese fichero también. Si el veredicto es `BLOQUEADO`, arregla lo que
   señale y vuelve a lanzarlo. **No commitees con un review en `BLOQUEADO`.** Es una puerta
   dura, no un consejo: el código que tú escribiste y testeaste comparte tus puntos ciegos;
   el reviewer arranca sin ellos.

> **Guard automático del cierre.** Un hook `Stop` (`scripts/cierre_guard.py`) bloquea (exit 2)
> si hay código (`src/`/`tests/`) **staged** sin que estén staged también el `review_*.md`, el
> `history.md` y el `current.md`, o si está todo staged pero sin commitear. Es a este cierre lo
> que `run_tests.py` es a los tests: la señal que faltaba. No salta mientras desarrollas (solo
> ancla en código staged, no en árbol sucio). Rationale: `docs/desafios/cierre-guard.md`.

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

**Regla anti-teléfono-descompuesto:** el resultado de cualquier subagente acaba en disco en
`progress/<algo>_<x>.md`. Como el runtime de los subagentes les impide escribir ficheros de
informe, **lo escribe el lanzador** a partir del texto que el subagente devuelve. Para el
reviewer: `progress/review_<feature>.md` con el dictamen y el veredicto `APROBADO`/`BLOQUEADO`
(ver §4, punto 6).

## 6. Tripwires diferidos (no actúes hasta que salten)

Mismo criterio que con los subagentes: no añadas maquinaria hasta que el problema sea real.

- **`history.md` engorda.** Es append-only y de lectura perezosa (§2): no entra en contexto
  al arrancar, así que crecer le cuesta disco, no contexto. **Léelo siempre con `grep`/sección
  concreta, nunca entero.** Solo cuando pase de ~600 líneas (o no consigas localizar una
  entrada pasada), archiva lo viejo a `progress/history-archive-AAAA.md` por fase/año. Antes
  de eso, no toques nada.

- **`progress/reviews/` acumula `review_*.md`.** No entran en contexto al arrancar (solo
  `current.md` lo hace), así que el coste es de claridad, no de tokens. Política de retiro:
  cuando la carpeta supere ~20 ficheros, borra los de features cerradas hace >30 días —
  su valor de referencia es mínimo: el diff ya vive en git y el cierre está en `history.md`.
  Los `progress/harness_review_*.md` se conservan indefinidamente (son auditorías del
  andamiaje, no gates de código).
