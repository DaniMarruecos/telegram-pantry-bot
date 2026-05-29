# Bitácora (append-only)

> Resúmenes de sesiones cerradas. Lo más reciente abajo. No se reescribe lo anterior.

---

## 2026-05-29 — Montaje del harness

Se inicializó el repo y la base del harness (dosis adaptada al tamaño del proyecto):
`CLAUDE.md`, `AGENTS.md`, `progress/`, `docs/`, `tests/` con LLM stubbeado, y un hook
`PostToolUse` que corre pytest al editar `.py`. Sin subagentes (ver tripwire en
`AGENTS.md`). Pendiente: empezar a construir el bot.
