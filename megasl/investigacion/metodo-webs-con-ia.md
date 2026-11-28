# Cómo se hacen hoy las mejores webs con IA (el método, no las webs)

Investigación del 28-11-2026 para la oficina de MEGA. Pregunta de Daniel: «no es ver 300 webs, sino cómo se hacen
las mejores webs con IA». Fuentes primarias: Anthropic (blog, cookbook, ingeniería, documentación de Claude Code,
skill `frontend-design`), los autores de las skills que usamos (Paul Bakaus, Leonxlnx, Emil Kowalski, Jakub Krehel,
Refero), Google (DESIGN.md) y practicantes con flujo documentado. Las citas van en su idioma original.
Comprobado en esta sesión: la API pública de tiradas de Impeccable (`GET https://impeccable.style/api/roll`)
responde 200 desde aquí; las copias de Taste e Impeccable instaladas en `megasl/.claude/skills/` **no traen sus
scripts** (solo texto); Node 22.23 está disponible.

---

## 1. Las 11 prácticas que separan un resultado de primer nivel de uno genérico

### 1. Separar al que diseña del que juzga, y hacerlo en bucle (no en una sola pasada)
El salto de calidad documentado viene de un **generador** y un **evaluador** distintos que iteran. El evaluador
abre la página de verdad (Playwright), la captura, la puntúa con criterios escritos y devuelve la crítica al
generador. Anthropic hizo de 5 a 15 vueltas por diseño; tras cada evaluación el generador decide «refinar o
cambiar de estética».
- Fuente: Anthropic Engineering, *Harness design for long-running application development*, 24-03-2026,
  https://www.anthropic.com/engineering/harness-design-long-running-apps
- Cita: «by separating frontend generation from frontend grading, we can create a feedback loop that drives the
  generator toward stronger outputs.» y «I ran 5 to 15 iterations per generation».
- Matiz que importa: «I regularly saw cases where I preferred a middle iteration over the last one». El bucle
  necesita un humano que elija, no solo una nota.

### 2. Criterios de nota escritos, con más peso en diseño y originalidad, y calibrados con el gusto del cliente
«¿Es bonito?» no se puede puntuar; «¿cumple nuestros principios?» sí. Anthropic usó cuatro criterios (calidad de
diseño, originalidad, oficio, funcionalidad), pesó más los dos primeros y **calibró al evaluador con ejemplos
puntuados de sus propias preferencias**.
- Fuente: el mismo artículo de Anthropic, 24-03-2026.
- Cita: «Is there evidence of custom decisions, or is this template layouts, library defaults, and AI-generated
  patterns? … Unmodified stock components … fail here.» / «I calibrated the evaluator using few-shot examples
  with detailed score breakdowns.»
- Aviso del mismo texto: la redacción del criterio arrastra el resultado («museum quality» empujó a todos los
  diseños hacia lo mismo). Los criterios se escriben con palabras del negocio, no con superlativos.

### 3. El modelo no puede tirar sus propios dados: la dirección la asigna un sorteo, no el modelo
Es el hallazgo más fuerte del año. Con 16 marcos creativos distintos, 30 de 35 respuestas propusieron **el mismo
concepto**. Pedir «descarta tus tres primeras ideas» lleva a la segunda idea por defecto. Y si el modelo genera 7
direcciones y elige «la más resonante», **elige siempre la misma**. La solución: el modelo propone, un script elige
al azar cuál se construye. Fue la mejora más grande de su campaña de pruebas.
- Fuente: Paul Bakaus / Impeccable, *The model can't roll its own dice*, julio de 2026 (unos 200 conceptos y
  2.600 $ en evaluaciones), https://impeccable.style/research
- Cita: «A varied shortlist still had a predictable winner … The variety disappeared at the choice.» y «the model
  proposed relevant directions; the script randomly assigned which one to build.»
- Lo mismo hace Taste v2: «A script deals three of 20 researched directions and the agent picks one»
  (Leonxlnx, v2.0.0, 13-10-2026, https://github.com/Leonxlnx/taste-skill).

### 4. La dirección sale de lo que solo tiene este cliente (su mundo, su material, su jerga)
Las tres fuentes principales coinciden. Taste v2 arranca haciendo inventario de «lo que solo tiene este cliente» y
exige que la idea «falle para el competidor más cercano». Su estudio de 247 webs de Awwwards y One Page Love
encontró que las mejores notas van con un concepto sacado del propio tema.
- Fuente: Leonxlnx, *The study* (`references/research.md`, muestra del 05-10-2026),
  https://github.com/Leonxlnx/taste-skill/blob/main/skills/taste-skill/references/research.md
- Cita: «high scores go with a concept taken from the subject, and low scores go with its absence. The weakest
  entries' ideas were recorded in words like "none beyond the standard dark SaaS launch formula"».
- Anthropic lo pone como primera regla de `frontend-design` (actualizada el 03-09-2026): «The subject's industry,
  subject matter, materials, and vernacular are where distinctive visual choices come from»
  (https://github.com/anthropics/skills/blob/main/skills/frontend-design/SKILL.md).
- Impeccable lo confirma con datos: para un producto de la televisión polaca salieron créditos de doblaje y
  teletexto; para herramientas de servidores, siempre terminales (*research*, julio de 2026).

### 5. Comprometerse primero con el concepto y pulir después (las prohibiciones vuelven tímido el trabajo)
Las listas de «nunca hagas X» mueven al modelo al siguiente cliché, no lo hacen creativo. Impeccable tenía cinco
prohibiciones por cada ánimo a comprometerse, y el resultado salía tímido. Al invertir el orden (comprometerse con
el concepto, luego refinar claridad y utilidad) logró «la mayor mejora individual de calidad».
- Fuente: Bakaus, *research*, julio de 2026: «Our safeguards were making the work timid … commit to the concept
  first, then refine its clarity and usefulness.»
- Y en su charla *The Dark Arts of Skill Engineering* (AI Engineer, 2026,
  https://ai.engineer/talks/SQMCtZX3trg-dark-arts-skill-engineering): «Named bans, applied to every project. Two
  deep flaws: it over-applies, and a ban just relocates the model to the next cluster.»
- Bakaus, *Impeccable by Design*, 22-06-2026 (https://www.paulbakaus.com/impeccable-by-design): «Today's antidote
  to slop becomes tomorrow's slop the moment everyone reaches for it.»

### 6. Muchas opciones baratas, enseñadas como imágenes, y el cliente remezcla
Los que mejor trabajan no presentan una propuesta: presentan muchas, rápido, en forma visual, y el cliente
combina. Lo dice el diseñador que construyó Claude Design: pide diez, la mayoría no valdrán, una o dos sí; luego
«me gusta la B y un poco de la D».
- Fuente: blog de Claude, *How the product designer who built Claude Design uses it*, 24-07-2026,
  https://claude.com/blog/how-the-product-designer-who-built-claude-design-uses-it-to-explore-ideas-before-building-them
- Cita: «Ask for ten options, then remix. Most of them won't be good, and that's fine; one or two will be. Then
  say, "I like option B and a little of option D. Give me five riffs that smoosh those together."»
- Técnica concreta para que las opciones difieran de verdad: pedir direcciones en ejes con nombre («que difieran en
  composición y jerarquía, no en color») y **compararlas primero en escala de grises**: «structure, density, and
  hierarchy had to carry the design» (Salman Ansari, *Avoid the AI Aesthetic*, 06-10-2026,
  https://salman.io/tech/avoid-the-ai-aesthetic). Figma hace lo mismo con su agente: tres variaciones lado a lado
  en el lienzo (blog de Figma, 04-11-2026).

### 7. Un sistema escrito y persistente (PRODUCT.md + DESIGN.md) con roles, no solo valores
El formato DESIGN.md de Google (abierto el 21-04-2026) junta tokens exactos en YAML con la prosa que explica para
qué sirve cada uno. Lo que más arrastra al agente es el **papel** de cada token («este color solo para la acción
principal»), no el hexadecimal. Impeccable separa el negocio (`PRODUCT.md`) del sistema visual (`DESIGN.md`).
- Fuente: Google Labs, spec de DESIGN.md, https://github.com/google-labs-code/design.md (anuncio:
  https://blog.google/innovation-and-ai/models-and-research/google-labs/stitch-design-md, 21-04-2026).
- Cita: «The tokens are the normative values; the prose provides context for how to apply them.»
- Refero, que publica más de 2.000 DESIGN.md extraídos de webs reales, insiste en que se toma el papel del token y
  no se copia: «choose one primary style direction, borrow only narrow details from secondary references,
  preserve source token roles» (Refero Skill, https://doc.refero.design/skill/overview). Nada de promediar varias
  referencias: el promedio es precisamente el aspecto de IA.
- Ojo: Claude Code no lee DESIGN.md solo; hay que enlazarlo desde CLAUDE.md o AGENTS.md
  (https://www.md-design.io/learn/what-is-design-md, 18-06-2026).

### 8. Referencias concretas, no adjetivos: y encerrar al diseñador con ellas
«Moderno, limpio, premium» no describe nada. Funciona darle al agente 1-2 webs que se quieren igualar
(capturadas con Playwright o como DESIGN.md) y reglas de «no hacer» del proyecto. Un practicante de agencia lo
resume así, y añade el truco del aislamiento: un subagente que solo ve el DESIGN.md y las referencias diverge; el
que ve todo el proyecto vuelve a la media.
- Fuente: r/ClaudeAI, hilo *Few months of /frontend-design + ui-ux-pro-max-skill…*, 02-05-2026,
  https://www.reddit.com/r/ClaudeAI/comments/1t24gan/
- Cita: «concrete references beat prose, isolated single-purpose agents work better than one big context window
  stuffed with everything.» / «Isolation is the trick. The model converges when it sees the whole project
  context.»
- Anthropic lo dice con otra altura: guiar «at the right altitude», ni hexadecimales impuestos ni consignas vagas
  (*Improving frontend design through Skills*, 12-11-2025,
  https://claude.com/blog/improving-frontend-design-through-skills).

### 9. Material real abundante: la foto verdadera manda, y no se enseña lo que no existe
El estudio de Taste midió la diferencia: las webs mejor puntuadas llevan **una mediana de 37 imágenes por página;
las flojas, 5**, y en el 68 % de las mejores una imagen ocupa al menos media primera pantalla. Su inspector
suspende una página con menos de cuatro imágenes reales y prohíbe huecos vacíos. Claude Design no tiene modelo de
imagen y su autor pide traer los activos reales.
- Fuente: Leonxlnx, *The study* §8 e `imagery.md` §1: «Top-scored pages carry far more imagery (a median of 37
  images against 5 on weak pages): the strong sites show, the weak ones tell.»
- Fuente: blog de Claude, 24-07-2026: «Claude Design doesn't have an image model … The better approach here is
  to bring in the logo and assets you already have.»
- Taste, regla de la casa: nunca «an empty box where a picture "will go"» (`imagery.md` §9).

### 10. Verificación con capturas reales en varios anchos, con evidencia y con tope de vueltas
La documentación de Claude Code pone la verificación como la palanca principal: darle algo que diga
«pasa / no pasa», por ejemplo una captura del navegador al lado de la maqueta, y pedir la evidencia. Los flujos
que funcionan capturan a 390 y 1440 (Taste también a 768), arreglan **los tres problemas más gordos** por vuelta y
paran en tres vueltas o cuando dejan de mejorar.
- Fuente: Anthropic, *Best practices for Claude Code* (consultada el 28-11-2026),
  https://code.claude.com/docs/en/best-practices: «Claude stops when the work looks done. If it has nothing to run
  that tells it whether the work actually is done, "looks done" is all it has to go on.»
- Fuente: Taste v2 (docs, https://www.tasteskill.dev/docs): «The agent reads its own screenshots, scores them …
  fixes the top three problems and inspects again. Three rounds at most.»
- Fuente: Keith Kurson, *The screenshot loop*, 15-05-2026 (https://keith.is/post/screenshot-loop): primero lo
  estructural y luego lo cosmético; tope de «three iterations without visible progress»; pausa en hitos para
  enseñar captura al humano.
- `frontend-design`: «taking screenshots to review if your environment supports it — a picture is worth 1000
  tokens.»

### 11. Un solo juego de instrucciones de diseño, y el oficio fino al final
Apilar skills de diseño solapadas tira del agente en direcciones distintas. Impeccable lo pone en su guía de uso.
Y el detalle (curvas, radios concéntricos, cifras tabulares, sombras) es una capa de pulido que se aplica cuando la
dirección ya está decidida: así lo plantean Emil Kowalski y Jakub Krehel, cuyas skills son listas de reglas
concretas, no generadores de dirección.
- Fuente: Impeccable, *Designing with Impeccable* (https://impeccable.style/designing): «Give it one clear set of
  design instructions. Overlapping design skills can pull the agent in different directions.»
- Fuente: Emil Kowalski, *Agents with Taste* (https://emilkowal.ski/ui/agents-with-taste): «Almost every "taste"
  decision has a logical reason if you look close enough … articulate clearly why something has to be done this
  way, set the rules, be strict.»
- Fuente: Jakub Krehel, *Details that make interfaces feel better* (https://jakub.kr/writing/details-that-make-interfaces-feel-better):
  «Great interfaces rarely come from a single thing. They're usually a collection of small things that compound».
- Bakaus añade la otra mitad: el humano elige el verbo. «humans choose direction, while agents translate that
  direction into implementation» (*Design at the Speed of Adjectives*, AI Engineer, 2026,
  https://ai.engineer/talks/v42opQpCy60-design-at-speed-adjectives).

**Práctica complementaria (memoria del gusto):** quien trabaja con clientes guarda las decisiones aceptadas y
rechazadas con su motivo y se las da al agente en cada sesión, porque el modelo no recuerda lo que el cliente tumbó
el martes (r/ClaudeAI, 02-05-2026: «Claude has no memory of what I rejected last Tuesday»; Marie-Claire Dean,
*Designpowers*, 26-03-2026: perfil de gusto con «anti-patterns you've rejected»).

---

## 2. Los errores típicos que producen «web de IA»

| Error | Por qué pasa | Fuente |
|---|---|---|
| **Dejar que el modelo elija sin guía**: sale el centro de la distribución (Inter, degradado morado, tres tarjetas). | «distributional convergence»: lo seguro domina los datos de entrenamiento. | Anthropic, 12-11-2025, *Improving frontend design through Skills* |
| **El índigo y el kit de Tailwind/shadcn sin tocar.** | El botón `bg-indigo-500` de Tailwind UI acabó en los datos de entrenamiento. | Adam Wathan en X, 07-08-2025: «leading to every AI generated UI on earth also being indigo» |
| **Cambiar un cliché por el siguiente**: prohibir Inter y morado lleva a crema + serif en cursiva + terracota, o negro + verde ácido. | Las prohibiciones reubican, no crean. | Bakaus, 22-06-2026 («2026 slop»); `frontend-design` §Process, lista de 5 rasgos de calibración |
| **La plantilla de sección**: titular + entradilla + botón, rejilla de tarjetas iguales, pasos 01/02/03, etiqueta en mayúsculas sobre cada título, «→» en los enlaces, una palabra del titular en otro color. | Es la «template chrome» que aparece sea cual sea el tema. | `frontend-design` (03-09-2026): «the commonest tells of a generated page»; Impeccable, catálogo de 68 reglas, https://impeccable.style/slop |
| **El mundo como pegatina**: una plantilla neutra con el color del cliente encima. | La intercambiabilidad viene del esqueleto, no de la piel. | Impeccable `mode-persuade.md` (citado en `calidad/critica-diseno-2026-11-28.md`) |
| **Elegir la dirección «más resonante» de una lista hecha por el propio modelo.** | La variedad desaparece en la elección. | Impeccable *research*, julio de 2026 |
| **Pocas fotos o ninguna, sustituidas por dibujos SVG, cajas vacías o fotos estiradas.** | El agente se salta las imágenes si nada le obliga. | Taste CHANGELOG v2: «ten pages built with the first v2 carried no real pictures at all» |
| **Movimiento de serie**: cada sección entra con fundido y subida. | Es el valor por defecto del generador. | `frontend-design`: «fade-and-slide-up entrances on each section … read as AI-generated» |
| **Textos de folleto**: «eleva tu flujo», «no es X, es Y», guiones largos en cada frase. | El texto hace tan plantilla una página como el diseño. | `frontend-design` §writing; Impeccable *slop*, categoría Copy |
| **Una sola pasada sin mirar el resultado renderizado.** | La generación de una vez no ve lo que ha hecho. | Anthropic, *Best practices* («looks done»); r/ClaudeAI, 16-06-2026 |
| **Sesiones largas y contexto atiborrado**: muchas pantallas en una sesión, todo el proyecto en el contexto del diseñador. | La calidad cae en las últimas pantallas y el modelo vuelve a la media. | withagents.dev, 19-05-2026 («sweet spot was 5-7 screens per session»); r/ClaudeAI, 02-05-2026 |
| **Promediar varias referencias.** | El promedio es justo el aspecto de IA. | Refero Skill: una dirección principal, detalles estrechos de las demás |
| **Superlativos en los criterios** («calidad de museo»). | La palabra del criterio arrastra a todos los diseños hacia lo mismo. | Anthropic, 24-03-2026 |

---

## 3. Comparación con nuestro proceso actual

Leído: `oficina/README.md`, `oficina/roles/director-arte.md`, `oficina/normas.md`,
`calidad/critica-diseno-2026-11-28.md` (y `estado.md`, `investigacion/evaluacion-herramientas.md`).

### Lo que hacemos bien (coincide con la práctica de primer nivel)
1. **Negocio antes que diseño** (`negocio.md`, `product-marketing.md`, mapa web, voz). Es la práctica 4.
2. **Quien diseña no se pone la nota** (norma 11) y la crítica la hace otro agente con rúbrica. Es la práctica 1
   en su forma de puerta.
3. **Fotos reales del negocio y fuera el banco de imágenes.** Es la práctica 9 en su intención.
4. **La prueba de la fontanería** (si cambias MEGA por otro negocio y la portada vale, no vale) es la misma prueba
   que Taste («fail for the nearest competitor») e Impeccable (veredicto de especificidad).
5. **Textos primero** (`copy-taste` antes del diseño) y lista de palabras de IA prohibidas.
6. **El método nuevo del director de arte** (7 candidatos del mundo del cliente, 1 dirección + 2 retadoras +
   tarjeta canon, elige Daniel) es el de Impeccable y va en la buena línea.
7. **Herramientas por evidencia** (norma 10) y UI/UX Pro Max descartada: el practicante de r/ClaudeAI llegó a la
   misma conclusión tras meses con ella.
8. **La crítica del 28-11 es buena**: identifica el esqueleto de plantilla, el mundo de ambulatorio y las fotos
   maltratadas con la regla que lo prohíbe en cada caso.

### Lo que nos falta (por orden de impacto)
1. **No tenemos dados.** Las skills se instalaron «solo texto»: sin `concept-seed` de Impeccable ni `draw.mjs` de
   Taste. Así, aunque el director genere 7 candidatos, **el modelo elige y elige lo previsible** (práctica 3). La
   propia crítica salió en modo degradado por esto («no he podido ejecutarla»).
2. **No hay bucle, hay una puerta.** El boceto se hizo de una vez, se criticó de una vez y se enseñó. Falta el ir y
   venir generador ↔ evaluador con capturas, tres problemas por vuelta, tope de vueltas y decisión «refinar o
   cambiar» (prácticas 1 y 10). Tampoco hay inspector automático (el `inspect.mjs` de Taste o el detector de
   Impeccable) que suspenda lo mecánico antes de gastar crítica humana.
3. **La nota no está calibrada con Daniel.** Hay «nota mínima» y «listón de Daniel», pero las 2-3 webs de listón
   siguen pendientes y no existe un registro de lo que le gusta y lo que no, con el porqué, que el crítico use como
   ejemplos (práctica 2 y memoria del gusto). Daniel ha suspendido dos veces y esos dos suspensos no están escritos
   como criterio reutilizable más allá de `estado.md`.
4. **Daniel ve documentos y bocetos completos, no opciones visuales baratas.** Se le enseñó una sola dirección y una
   portada larga entera. La práctica es enseñar muchas primeras pantallas, en imagen, y que él remezcle
   (práctica 6).
5. **Demasiadas skills a la vez.** El director lee seis skills de diseño y hay 22 carpetas en `.claude/skills/`.
   Impeccable avisa de que se pisan (práctica 11). `frontend-design` e Impeccable dicen casi lo mismo (Impeccable
   nació de ella); Emil y Jakub son de pulido, no de dirección.
6. **El material real llega tarde.** Las fotos son el cuello de botella (`estado.md`), pero el diseño se hizo antes
   de tenerlas, y se enseñaron huecos de foto y 25 chips de «por confirmar». Con 5 imágenes, cualquier dirección es
   una piel (práctica 9).
7. **Sin DESIGN.md con papeles.** Tenemos `diseno/direccion.md` (prosa larga) y `diseno/tokens.css` (valores sin
   papel). Falta el formato que une ambos y un `PRODUCT.md` que Impeccable pueda cargar (práctica 7).
8. **Se diseñan dos páginas enteras de golpe** (portada de 10 pantallas en móvil y encimeras). Lo eficaz es una
   primera pantalla, luego la portada corta, luego el resto.
9. **Contradicción interna a resolver:** la crítica del 28-11 propone **Archivo** para «El despiece», y la norma 12
   prohíbe Archivo. O se cambia la propuesta o Daniel hace una excepción explícita.
10. **Riesgo a vigilar en construcción:** la base es *Accessible Astro Starter*. Si dev-front usa sus componentes
    tal cual, el criterio de Anthropic los suspende («Unmodified stock components … fail»). Sirve la base técnica,
    no su aspecto.

---

## 4. Proceso recomendado para la próxima dirección visual de MEGA

Principio: **material real → gusto de Daniel escrito → sorteo de direcciones → muchas primeras pantallas en
imagen → Daniel remezcla → una sola pantalla construida → bucle de capturas con crítico aislado → puerta del
jefe**. Una dirección no llega a Daniel si no ha pasado por el bucle.

### Paso 0. Lo que tiene que decidir o activar Daniel (antes de empezar)
| Qué | Para qué | Coste y riesgo | Cómo |
|---|---|---|---|
| **A. Permitir los scripts de Taste v2** (instalar la carpeta completa, fijada a un commit) | Dados de dirección (`draw.mjs`), inspector en navegador a 1440/768/390 (`inspect.mjs`), `lint.mjs`, bucle de tres vueltas | Bajo: scripts de Node 22 sin dependencias, sin claves; usan el Chromium de Playwright que ya tenemos. Norma 10: lo decide Daniel | `npx skills add github.com/Leonxlnx/taste-skill --skill design-taste-frontend` o clonar y copiar `skills/taste-skill/` entera |
| **B. Elegir cómo tirar los dados de Impeccable** | `concept-seed` (sorteo + retadoras del catálogo revisado a mano) y, con el motor, detector y modo *live* (Astro soportado) | Opción ligera: la API pública `GET https://impeccable.style/api/roll` (probada hoy, 200) con `DO_NOT_TRACK=1`. Opción completa: dejar que el lanzador descargue el motor en Rust v0.1.31 (comprueba SHA-256). **No iniciar sesión** (sube DESIGN.md y críticas a su cuenta) | Daniel elige ligera o completa |
| **C. Sesión de fotos de 1-2 horas con el móvil** | Sin material, no hay dirección | Ninguno técnico. Es lo que más mejora el resultado | Lista de `diseno/direccion.md` §6.3 + **10-12 muestras de melamina y compacto fotografiadas de frente con luz de día** (propuesta de la crítica) + fachada, mostrador, máquinas, personas si dan permiso |
| **D. Su listón y su gusto** | Calibrar al crítico | 30 minutos | 2-3 webs de listón + marcar «me gusta / no me gusta, porque…» en 15-20 capturas que le prepare la oficina |
| **E. Opcional: generación de imagen para maquetas** | Impeccable «comp-led»: una maqueta en imagen empuja la composición más allá de lo que el modelo construiría en código | Clave de API de un generador de imágenes: la pone Daniel en `.env`, nunca en el chat | Solo si las primeras pantallas en HTML se quedan cortas |
| **F. Opcional: Refero Pro (MCP)** | Búsqueda de estilos y pantallas reales con DESIGN.md | De pago. No imprescindible: `styles.refero.design` se puede ver gratis | `claude mcp add --transport http refero https://api.refero.design/mcp` |

Claude Design no hace falta: el tablero de opciones se puede publicar como enlace privado de claude.ai (ya lo
usamos) para que Daniel comente. Figma MCP tampoco: no hay diseñador con Figma en el equipo.

### Paso 1. Material y contenido reales (analista, redactor, jefe) · 1 sesión
- Inventario de **8-12 cosas que solo tiene MEGA** (Taste paso 1): Mendívil 24, 1989, el tablero de 2440 × 1220, el
  despiece de la seccionadora, el muestrario, los cantos hasta 15 mm, los precios de la melamina, el corte gratis a
  escuadra, la división «Lo montas tú / Te lo hacemos». Solo datos de `negocio.md`.
- Textos de la portada completos con `copy-taste`, ya sin «por confirmar» a la vista: lo dudoso va a una hoja aparte
  para el negocio y en el boceto se quita el bloque.
- Fotos de la sesión del paso 0C, recortadas a su tamaño nativo. Regla: ninguna foto por encima de su tamaño real;
  ningún hueco de foto en nada que vea Daniel.
- Herramienta: skills `copy-taste` y `product-marketing`; Playwright solo para capturar megasl.com si hace falta.

### Paso 2. El gusto de Daniel por escrito (investigador de diseño + Daniel) · 30 min de Daniel
- Crear `diseno/gusto-daniel.md`: listón (2-3 webs), lo que le gusta y lo que no, con su motivo, y **los dos
  suspensos** convertidos en reglas («1/10: frío, técnico, condensado, cajas y tablas»; «horrenda: plantilla de
  negocio local, verde de ambulatorio, sin madera, obra a medio hacer»).
- Ese fichero es la calibración del crítico (práctica 2) y la memoria del gusto. Se amplía tras cada ronda.
- Herramienta: Playwright para capturar las 15-20 referencias a 1440 y 390; página privada de claude.ai para que
  Daniel marque.

### Paso 3. Contexto persistente (director de arte) · 1 hora
- `megasl/PRODUCT.md` en el formato de Impeccable (público, tarea principal, restricciones, «no inventar precios ni
  disponibilidad»).
- **Una sola guía de diseño para el director: Impeccable** (método de dirección y crítica). Taste entra como
  inspector y por sus reglas de fotos y página corta. `frontend-design` queda como referencia, no como segunda guía.
  Emil, Jakub y `web-design-guidelines` solo en el paso 8 (pulido). Quitar del director el resto.

### Paso 4. Direcciones por sorteo, enseñadas como primeras pantallas (director de arte) · 1 sesión
1. `new-work-world`: escena real, el surco (las tres webs de la categoría: verde de barrio, industrial negra,
   artesana crema) y 7 candidatos del mundo de MEGA en tres familias (papel, material, señalética…). «El despiece»
   de la crítica entra como un candidato más, no como ganador puesto.
2. **El sorteo elige**, no el modelo: `concept-seed` (opción completa) o la API `api/roll` + `draw.mjs` de Taste
   (opción ligera). Salen 1 dirección asignada + 2 retadoras + la tarjeta canon (lo estándar bien hecho).
3. Cada dirección la construye **un subagente aislado** que solo ve `PRODUCT.md`, los textos, las fotos, el
   inventario y `gusto-daniel.md` (práctica 8). Entrega **solo la primera pantalla** de la portada en HTML estático,
   a 390 y 1440, con fotos y textos reales.
4. Antes de enseñarlas: comparación en **escala de grises** (¿se sostiene sin el color?) y prueba de la fontanería.
   La que no pasa, se repite con otra tirada.
- Herramientas: Impeccable (`new-work-world.md`, `mode-persuade.md`), Taste `draw.mjs`, Playwright para capturas.

### Paso 5. Daniel elige y remezcla (Daniel + jefe) · 20 min de Daniel
- Página privada de claude.ai con las 4 tarjetas (asignada, 2 retadoras, canon), cada una con su primera pantalla en
  móvil y escritorio, su tesis en una frase y su riesgo honesto.
- Daniel puede decir «la B con el titular de la C» o «otra tirada». Lo que diga va a `gusto-daniel.md`.
- Si ninguna le convence tras dos tiradas, se le pregunta qué cualidad falta (regla de Impeccable) antes de seguir.

### Paso 6. Contrato y sistema (director de arte) · 1 hora
- Contrato de dirección de Impeccable en seis bloques: THESIS, OWN-WORLD, STORY, FIRST VIEWPORT, FORM (con la
  referencia de la tirada) y FINISH.
- `megasl/DESIGN.md` en el formato de Google: tokens en YAML **con su papel en prosa** (p. ej. «rojo lápiz: solo
  cotas, nunca error ni dato dudoso»), y enlace desde `megasl/CLAUDE.md` para que dev-front lo lea siempre.
  `diseno/tokens.css` se genera desde ahí.

### Paso 7. Una sola pantalla construida en Astro (dev front) · 1 sesión
- Primero la portada corta (3 pantallas como máximo, regla de Taste con menos de 8 fotos), no la web entera.
- Componentes propios hechos para esta dirección; de Accessible Astro Starter se toma la base técnica y la
  accesibilidad, no su aspecto.
- Un solo momento memorable (p. ej. «Tu despiece» si gana esa dirección), el resto callado.
- Herramienta: Impeccable `craft-floor.md` antes de cada cambio.

### Paso 8. Bucle de capturas con crítico aislado (dev front + control de calidad) · hasta 3 vueltas
Cada vuelta:
1. Inspector automático: `inspect.mjs` y `lint.mjs` de Taste (y `impeccable detect` si hay motor) a 1440/768/390.
   Todo FAIL se arregla antes de seguir.
2. **Crítico en otro subagente** que no ha diseñado: abre la página con Playwright, la compara con el contrato del
   paso 6 y, **lado a lado**, con las webs de listón; puntúa los cuatro criterios de Anthropic (diseño y
   originalidad pesan doble) calibrado con `gusto-daniel.md`; devuelve los **tres problemas** más gordos con su
   captura.
3. Dev front arregla esos tres y decide: refinar o, si la nota no sube, volver al paso 5 con otra dirección.
4. Se guardan las capturas de cada vuelta: a veces la buena es la de en medio.
- Al final, pulido con Emil Kowalski (movimiento) y Jakub Krehel (radios, sombras, cifras), `web-design-guidelines`
  y accesibilidad.

### Paso 9. Puerta del jefe y entrega a Daniel
- El jefe mira **el resultado**, no la justificación: capturas finales junto a las webs de listón, prueba de la
  fontanería, cero huecos y cero «por confirmar» a la vista.
- Pasa → enlace privado a Daniel. Con el motor de Impeccable, los retoques finos se pueden hacer con Daniel en modo
  *live* (elige un elemento, compara tres variantes en la propia página, acepta una).
- Cada «me gusta / no me gusta» de Daniel vuelve a `gusto-daniel.md`.

### Paso 10. Extender al resto
- Encimeras y las demás páginas, de una en una y en sesiones cortas, siguiendo `DESIGN.md`; se actualiza el
  `DESIGN.md` solo con cambios intencionados (comando `document` de Impeccable).

### Cambios que habría que hacer en la oficina (los decide el jefe)
- `roles/director-arte.md`: añadir pasos 2, 4 (sorteo, subagentes aislados, solo primera pantalla, escala de
  grises) y 6 (DESIGN.md); reducir sus skills a Impeccable + reglas de fotos de Taste.
- `roles/calidad.md`: el bucle del paso 8, con calibración por `gusto-daniel.md` y tope de tres vueltas.
- `oficina/README.md`, puerta de diseño: «nada llega a Daniel sin bucle, sin listón al lado y con huecos a la vista».
- `normas.md` 12: resolver lo de Archivo.
