# Review — Preparación de despliegue (Fase 4, paso 2): DB_PATH configurable + build script

> Auditoría en frío del `git diff --staged` por el subagente `reviewer`. Persistido por el
> lanzador (AGENTS.md §4). Feature: `DB_PATH` configurable en `src/bot.py` (`_ruta_db`) con
> tests, documentado en `.env.example`; `scripts/build_deploy.py` (genera el zip de deploy con
> solo `src/` + requirements runtime); `dist/` en `.gitignore`; `progress/current.md` actualizado.

## Capa 1 — Invariantes
- **Borrado/edición sin confirmación:** OK — el diff no toca ningún camino de borrado/edición de items. `_ruta_db` solo lee una env var; `build_deploy.py` solo borra/escribe `dist/casita-deploy.zip` (artefacto de build, no datos de usuario).
- **Cero borrado automático:** OK — no hay `DELETE`. El único `unlink()` (build_deploy.py:53) es sobre el zip de salida, fuera del dominio del bot.
- **LLM caído falla limpio:** OK — sin cambios en el camino LLM. `crear_cliente()`/`analizar_mensaje` intactos.
- **Filtro de chat_id:** OK — ambas capas (`filters.Chat` en bot.py:74 y defensa en bot.py:37) intactas. El cambio en `main()` es solo la ruta de la BD.
- **Código nuevo con test que stubea el LLM:** OK — `_ruta_db` tiene dos tests (test_bot.py:93-100) que cubren default y override, sin tocar el LLM. `build_deploy.py` es script de tooling (no lógica del bot); no testearlo es defendible. Suite: **151 passed** (coincide con `current.md`).

## Capa 2 — Calidad
- **Wiring correcto:** `_ruta_db()` devuelve `str`; `db.conectar(path: str)` (db.py:24) lo acepta directamente. Correcto.
- **`requirements_runtime()` (build_deploy.py:33-39):** corte en `# Desarrollo` correcto; `"\n".join(...).rstrip() + "\n"` produce las 4 deps de runtime sin la sección de dev. Una sola fuente de verdad bien resuelta.
- **`src/__init__.py` existe** y entra por el glob `*.py`, así que el zip es importable y `python -m src.bot` funciona. El filtro `__pycache__` es correcto.
- **Inconsistencia menor de doc (no bloqueante):** build_deploy.py:14 listaba las env vars del panel omitiendo `DB_PATH` — justo la variable que introduce esta feature. Conviene añadirla para coherencia con `.env.example` y `current.md`. Cosmético.
- **`progress/current.md`:** refleja el estado actual (151 tests, DB_PATH, artefacto, riesgo de puerto resuelto). No quedó vacío ni stale.
- **Stage limpio:** `dist/` en `.gitignore` y no trackeado; sin ficheros temporales colados, sin `print()` de debug en código del bot, sin TODOs.

## Veredicto
La feature es correcta, está testeada y respeta todos los invariantes. La única observación (DB_PATH ausente del docstring de build_deploy.py:14) era cosmética. **Corregida tras el review** por el lanzador.

APROBADO
