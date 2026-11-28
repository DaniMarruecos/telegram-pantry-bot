# Normas para todos los puestos de la oficina

1. **Antes de empezar lee:** `megasl/CLAUDE.md`, `megasl/negocio.md`, tu ficha de `oficina/roles/` y las
   entregas previas que tu ficha te indique. Si existe `megasl/.agents/product-marketing.md`, léelo.
2. **Datos:** solo los verificados de `negocio.md` o de una fuente que cites (enlace y fecha).
   Lo dudoso lo marcas como `[confirmar]`. Precios, cifras, testimonios y servicios nuevos: nunca inventados.
3. **El negocio manda:** MEGA es un almacén de carpintería y taller de barrio, con 2 empleados, desde 1989.
   Atiende a profesionales y particulares. La web tiene que traer pedidos de presupuesto concretos.
4. **Idioma y tono:** español de España, de tú, cercano y serio. Frases cortas. En positivo.
   Lista de palabras y giros prohibidos (suenan a IA o a folleto): descubre, sumérgete, experiencia única,
   soluciones integrales, calidad premium, pasión por, en el corazón de, eleva, transforma, innovador,
   a otro nivel, hecho con amor, tu socio de confianza, sin complicaciones, "no es solo X, es Y",
   enumeraciones de tres adjetivos, signos de exclamación, emojis.
5. **Investigación:** usa WebSearch o `mcp__Parallel_Search__web_search` / `web_fetch` (cárgalas con ToolSearch).
   El proxy de la sesión solo deja entrar por `curl`/navegador a algunos dominios (ver `estado.md`).
   Si necesitas otro dominio para capturas, apúntalo en tu informe y sigue con `web_fetch`.
6. **Navegador:** `require('playwright')` funciona; `chromium.launch()` sin opciones. Capturas a 390 px (móvil)
   y 1440 px (escritorio).
7. **Entregas:** en los ficheros que marca tu ficha, en markdown claro. Archivos pesados (capturas, crudos)
   en el scratchpad que te indique el jefe.
8. **Git:** el jefe hace los commits. Tú dejas los ficheros escritos.
9. **Informe final al jefe:** máximo 15 líneas: qué has entregado (rutas), las 3 decisiones clave con su
   porqué, lo que queda `[confirmar]` y lo que te ha bloqueado.
10. **Herramientas con criterio:** una skill o un plugin entra solo si resuelve un problema concreto de esta
    web, después de leerlo por dentro, y se comprueba sobre nuestro trabajo que aporta. Se instala lo mínimo;
    lo que no se usa, fuera. Instalar o ejecutar binarios y scripts de terceros lo decide Daniel.
11. **Autocrítica, nunca:** quien hace una pieza no se pone la nota. La crítica la hace otro puesto.
12. **Fuera lo típico (Daniel, 28-11-2026):** "no quiero típica web con típica tipografía". Prohibidas por defecto
    las tipografías de mil webs (Inter, Roboto, Open Sans, Lato, Montserrat, Poppins, Raleway, Nunito, DM Sans,
    Manrope, Space Grotesk, Plus Jakarta Sans, Outfit, Sora, Playfair Display, Cormorant, Lora, Merriweather,
    Fraunces, Instrument Serif, EB Garamond, Hepta Slab, Atkinson Hyperlegible, Archivo) y las composiciones de
    plantilla (portada + rejilla de 3 + pasos 1-2-3 + quiénes somos + pie con llamada).
