---
fecha: 2026-06-11
---

**Desafío:** las tools MCP de JustRunMy.App para variables de entorno
(`jrnm_set_env_vars`, `jrnm_update_env_var`, `jrnm_get_env_vars`) reciben y devuelven el
valor en claro como parámetro de la llamada. Si el agente las usa con secretos
(`TELEGRAM_TOKEN`, `OPENAI_API_KEY`), el valor queda materializado en el chat de la
sesión — viola la regla de secretos de `CLAUDE.md` por diseño, sin importar qué haga la
plataforma con el dato después (cifrado en reposo, etc.).

**Buscamos:** si JustRunMy.App ofrece un mecanismo de secretos separado de las env vars
(referencia/vault) que evite que el agente vea el valor.

**Hallazgos:**
- No hay un vault de secretos separado: "Environment Variables" del panel es el único
  mecanismo, y la API/MCP lo expone en claro tanto al leer como al escribir.
- El problema no es de la plataforma sino de la tool: cualquier MCP tool que exija el
  valor literal como parámetro obliga al agente a conocerlo para poder llamarla.

**Decisión:**
- Secretos (`TELEGRAM_TOKEN`, `OPENAI_API_KEY`): los configura Dani a mano en el panel
  web de JustRunMy.App. El agente **no** llama a `jrnm_set_env_vars`,
  `jrnm_update_env_var` ni `jrnm_get_env_vars` (ésta última devuelve todas las vars
  juntas, no se puede filtrar — leerla expone los secretos igual que escribirla).
- No-secretos (`LOG_LEVEL`, `DB_PATH`, `CHAT_ID` — identifica un grupo privado pero no
  es credencial): se pueden gestionar vía MCP sin restricción.
- Resto de tools MCP de JustRunMy.App (status, logs, restart, ports, deploy info,
  comando/imagen, quotas, volúmenes) no tocan valores de secretos → libres de usar.

**Si un secreto real ya se materializó en un chat anterior:** se considera comprometido
→ rotar (Telegram: `/revoke` en BotFather; OpenAI: revocar key en el dashboard de
platform.openai.com).
