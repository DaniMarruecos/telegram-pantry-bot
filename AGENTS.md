# AGENTS.md — Mapa de navegación

> Punto de entrada para cualquier agente que trabaje aquí. **No es una biblia: es un mapa.**
> Lee solo lo que necesites cuando lo necesites (divulgación progresiva).

## 1. Antes de empezar (siempre)

1. Lee `progress/current.md` — estado vivo del proyecto: qué existe y qué viene.
2. **No leas `src/` ni `tests/` en el arranque.** Lee solo el fichero que la tarea
   concreta necesite, cuando lo necesite. La orientación viene de `current.md`, no
   de recorrer el código.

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

## 5. Cuándo escalar a subagentes (tripwire)

Hoy NO usamos subagentes: el proyecto cabe en una ventana de contexto y lo construye una
persona supervisando. La estructura líder/implementador/revisor resuelve el problema de
*profundidad* (llenar el contexto), no el de *anchura* (más dominios). Añadir frigo,
despensa, etc. es anchura → no la dispara.

**Añade subagentes solo cuando salte alguno de estos, no antes:**

- Orientarte para una tarea típica te obliga a leer regularmente >5-6 ficheros antes de
  tocar código.
- Una sesión se queda sin contexto **antes** de terminar una feature.
- Quieres trabajar dos features en paralelo.
- Empiezas a dejar correr trabajo sin supervisarlo.

**Cómo añadirlos (es aditivo, no reescribe nada):** crea `.claude/agents/implementer.md`
y `.claude/agents/reviewer.md`, y haz que escriban resultados en `progress/impl_<x>.md` /
`progress/review_<x>.md` devolviendo solo una línea de referencia (regla
anti-teléfono-descompuesto). El sustrato que ya tienes (este mapa + `progress/` + `docs/`
+ tests) es justo lo que esos subagentes necesitan para auto-orientarse en frío.
