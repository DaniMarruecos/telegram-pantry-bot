# Review — Fases 3-4: ruff/pre-push + dead-man's switch + backup mensual

**Fecha:** 2026-06-12 · **Reviewer:** subagente en frío sobre `git diff --staged`
**Dos rondas:** 1ª BLOQUEADO → corregido → 2ª APROBADO.

## Ronda 1 — BLOQUEADO

- **Bloqueante:** `enviar_backup` (async, orquesta copia + envío Telegram + limpieza)
  era código nuevo sin test, violando "todo código con su test". El repo ya tenía el
  patrón (`test_bot.py`: `pytest.mark.asyncio` + `AsyncMock`).
- Menor: docstring de `arrancar_scheduler` decía "job diario" registrando dos jobs.
- Validados sin hallazgo: chat_id autorizado en backup; `HEALTHCHECK_URL` nunca se
  loguea; guard "ruff no instalado" del hook no enmascara lint real; sh del pre-push
  válido en Git for Windows; `Connection.backup` bien usado, sin fugas.

## Correcciones aplicadas

- `TestEnviarBackup`: 3 tests async — éxito (documento al chat autorizado, temporal
  limpiado), fallo de Telegram (no propaga, limpia), fallo de copia (no propaga,
  no envía nada).
- Docstring actualizado.

## Ronda 2 — APROBADO

- Bloqueante cerrado; bordes bien cubiertos (limpieza en `finally` incluso con envío
  fallido; nunca se envía documento si la copia falló). 190/190 verdes, ruff limpio.
- Cosmético corregido tras el review: contador de tests en `current.md` 187→190.
