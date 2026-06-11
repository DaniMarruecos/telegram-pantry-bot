# Review — despliegue-redeploy-bloqueado (cierre 2026-06-11)

## Capa 1 — Invariantes
- Borrado/edición sin confirmación: OK (sin código en el diff, no aplica).
- Cero borrado automático: OK (sin código en el diff, no aplica).
- LLM caído falla limpio: OK (sin código en el diff, no aplica).
- Filtro de chat_id: OK (sin código en el diff; el fix ya fue commiteado en a82ffd1, fuera de este diff).
- Todo código nuevo con test: OK (no hay código nuevo en este diff, solo documentación).
- Regla de secretos: OK — no hay tokens/keys/URLs con credenciales literales en `progress/current.md` ni `progress/history.md`. El `chat.id = -5218911718` (history.md) está cubierto por la decisión ya documentada en `docs/desafios/mcp-secretos.md` (CHAT_ID = no-secreto, identifica grupo pero no es credencial).

## Capa 2 — Calidad
- Contenido nuevo aporta contexto real (no es paráfrasis de código): describe un bloqueo de infraestructura/permisos no inferible del código.
- Coherencia de IDs (`a82ffd1`, app `35448`) correcta entre `current.md` e `history.md`. El relato de Bug1 (KeyError TELEGRAM_KEY/TELEGRAM_TOKEN) y Bug2 (chat_ids→chat_id) coincide en ambos ficheros y con el mensaje del commit `a82ffd1`.
- El bloque BLOQUEADO es accionable: da 3 opciones concretas (A/B/C) para la siguiente sesión, explica por qué se denegaron los dos intentos, y deja explícito "no reintentar sin autorización".
- "Sin resolver, aparcado" en `history.md` reitera correctamente los pendientes ya conocidos (Free App Timer, rotación de token JustRunMy, posible OPENAI_API_KEY read-only) sin contradecir entradas anteriores.

## Hallazgos menores (corregidos tras el dictamen, no bloqueantes)
- `current.md` decía "151 verdes" en la cabecera mientras el resto del fichero ya decía "153 tests verdes" — corregido a 153.
- "Tareas pendientes" listaba pasos ya completados (configurar env vars, obtener CHAT_ID) — actualizada para reflejar el estado real (redeploy bloqueado, smoke test pendiente, DB_PATH sin apuntar al volumen, verificar permisos de OPENAI_API_KEY).
- La nota "posible secreto adicional expuesto" sobre `jrnm_get_app_deploy_info_using_git` quedó resuelta: esta sesión intentó esa llamada y fue denegada por el clasificador, por lo que ninguna credencial de push se materializó. Nota eliminada.

## Veredicto
APROBADO
