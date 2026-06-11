# Review — fix fuga TELEGRAM_TOKEN en logs httpx (2026-06-11)

## Capa 1 — Invariantes
- Borrado/edición sin confirmación: OK (diff no toca lógica de borrado/edición).
- Cero borrado automático: OK (no aplica).
- LLM caído falla limpio: OK (no aplica, diff no toca `llm.py`/`dispatcher.py`).
- Filtro de chat_id: OK (`_filtro_mensajes` no se modifica; tests de filtro siguen pasando).
- Todo código nuevo va con test, y el test stubea el LLM: OK — `_configurar_logging` tiene
  test propio (`tests/test_bot.py:123-129`), no requiere LLM.
- Secretos nunca en claro: OK — revisado `progress/current.md` y `progress/history.md`,
  ningún token/clave materializado; solo se describe el mecanismo de la fuga y el plan de
  rotación, en abstracto (`<TOKEN>`, `<url-con-credenciales>`).

## Capa 2 — Calidad

- **Cobertura del fix**: verificada empíricamente. `httpx` es el único logger que emite la
  URL completa con el token a nivel INFO; con `httpx` silenciado a `WARNING`, ni siquiera a
  `LOG_LEVEL=DEBUG` se filtra la URL vía `httpcore` o `telegram`. El fix en
  `src/bot.py` (`logging.getLogger("httpx").setLevel(logging.WARNING)`) cubre el
  problema descrito de forma completa, no parcial.
- **El fix es independiente de `LOG_LEVEL`**: correcto y deliberado — incluso si alguien
  pone `LOG_LEVEL=DEBUG` en producción para depurar, el token sigue protegido. Buen diseño.
- **Test (`tests/test_bot.py:123-129`)**: verifica el comportamiento observable
  (`logging.getLogger("httpx").level == logging.WARNING`) tras llamar a
  `_configurar_logging()` con `LOG_LEVEL=DEBUG` y el logger reseteado a `NOTSET` antes.
  Ejercita la intención real (silenciar httpx pase lo que pase con `LOG_LEVEL`), no solo
  un detalle de implementación. Suite completa (154 tests) pasa.
- **Refactor `main()`**: extracción limpia, `_configurar_logging()` reemplaza el bloque
  inline sin cambiar semántica de `LOG_LEVEL` (mismo `getattr`/formato/nivel).
- **Documentación (`progress/current.md`, `progress/history.md`)**: refleja con precisión
  el estado real (bot vivo, redeploy resuelto vía rama `deploy`, fuga de token y mitigación,
  pendiente de rotación). `current.md` no quedó vacío ni desactualizado; condensa
  correctamente el historial extenso de la sesión anterior. Buena higiene de cierre.
- Sin `print()` de debug, sin TODOs huérfanos, sin ficheros temporales en stage.

Sin hallazgos bloqueantes.

## Veredicto
APROBADO
