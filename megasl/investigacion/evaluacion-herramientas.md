# Evaluación de herramientas de diseño (28-11-2026)

## A. Skills de dirección visual y de crítica (4 repositorios)

Evaluadas el 28-11-2026 leyendo cada repositorio por dentro. **No se ha ejecutado ningún script ni se ha instalado nada.**
- Clones (scratchpad de la sesión): `diseno/repos/` (impeccable 2fc5e14, taste-skill 952435f, copy-taste 8f1f602,
  anthropics/skills e4bb5d9) y `evaluacion/repos/nextlevelbuilder_ui-ux-pro-max-skill` (11ca2b3, clonado hoy).
- Estrellas: la API de GitHub y la página de GitHub responden 403 desde esta sesión. Las cifras salen de
  `img.shields.io/github/stars/<repo>.json` vía `web_fetch` (caché con la fecha entre paréntesis). Son redondeadas.
- Prueba: las reglas de cada repo aplicadas **a mano** al boceto del director de arte (`director-arte/boceto/`:
  `index.html`, `encimeras.html`, `site.css`, `tokens.css`) y a sus capturas a 1440 y 390 px.

### Qué se busca
Daniel ve el boceto «horrendo», con pinta de plantilla. Hacen falta dos cosas: **(1) un método serio para crear la
dirección visual** y **(2) una crítica independiente que diga qué lo hace parecer plantilla**.

### Primero, lo importante
- **El boceto pasa casi todas las comprobaciones mecánicas** de estas skills: contraste AA, toques de 48 px, foco
  visible, selección y cursor con el color de la marca, cifras tabulares, sin crema, sin etiquetas en mayúsculas,
  sin texto en degradado, sin tarjetas con icono, un solo guion largo. Por eso un detector automático no lo
  salvaría: **el problema es de composición, no de acabado.**
- Lo que sí lo detecta es el **juicio de especificidad**: cambia MEGA por una fontanería y la portada sigue valiendo.
  La estructura es la de cualquier comercio local: titular grande + teléfono + dos botones, rejilla de tres
  preguntas (dos veces), pasos 1-2-3, «Somos dos» con cita, pie oscuro de cuatro columnas. Solo tres piezas son
  de MEGA: el tablero dibujado con cotas y precios, el formulario con forma y cota, y el muestrario de compacto.
- La frase que mejor lo resume es de impeccable (`mode-persuade.md`): *«un mundo reducido a un acento sobre una
  plantilla neutra es la plantilla de la categoría con una pegatina»*. El «taller de Mendívil» hoy es eso: banda
  verde claro, pie verde oscuro y marcas rojas sobre una maqueta de plantilla.

### A1. pbakaus/impeccable
- **Qué hay**: un monorepo grande (5.034 ficheros). Lo que cuenta es la skill `impeccable`: `SKILL.md` (89 líneas),
  45 referencias en `reference/` (las clave: `new-work.md`, `new-work-world.md`, `mode-persuade.md`, `craft-floor.md`,
  `critique.md`, `critique-rubric.md`), 5 subagentes en `agents/` (documentador, revisor final, de movimiento…)
  y `scripts/` con el lanzador `impeccable` (sh) y `.cmd`, JS de navegador para el modo «live», un índice de fuentes
  y `engine-checksums.txt`. El motor es un **binario en Rust** (`crates/`: detector, navegador por CDP, capturas,
  MCP, cuentas e inicio de sesión, generación de imágenes) que **no viene en el repo**: se descarga.
  También hay extensión de navegador, plugin de VS Code y copias de la skill para 20 agentes.
- **Datos**: Apache-2.0 (+ `NOTICE.md`; nació de `frontend-design` de Anthropic) · último commit 26-11-2026
  (2fc5e14, v4.11.1, motor 0.1.31) · ~86.000★ (shields, 25-10-2026).
- **Método en 5 líneas**:
  1. Contexto primero: `PRODUCT.md` (negocio) y `DESIGN.md` (sistema visual); elegir el modo de la página
     (la portada de MEGA es «Persuade»: el visitante decide y actúa).
  2. Nombrar el mecanismo único, la escena real del cliente y «la página que esta categoría siempre hace» (el
     surco). La lectura literal del encargo cuenta como surco: como mucho, un candidato.
  3. Siete candidatos del mundo cultural del cliente, de al menos tres familias de material; convertirlos en
     direcciones completas.
  4. Un sorteo (`concept-seed`) asigna una dirección y reparte «retadoras»; se presenta **una dirección
     comprometida + retadoras + una tarjeta «canon» (lo estándar bien hecho)** y el cliente elige.
  5. Construir leyendo `craft-floor.md` antes de cada cambio; criticar con dos evaluaciones aisladas en
     subagentes distintos (A: juicio de diseño con rúbrica; B: detector y navegador) y sintetizar.
- **Qué exige ejecutar y qué hace**:
  - `scripts/impeccable` (sh): busca el motor en `bin/<so>-<arq>/`, `~/.impeccable/bin`, una caché por versión o el
    PATH; si no lo encuentra, **lo descarga de `github.com/pbakaus/impeccable/releases/engine-v0.1.31/`** y comprueba
    su SHA-256 contra `engine-checksums.txt` (si no cuadra, se niega). Bien hecho como lanzador.
  - El binario: `context` (carga PRODUCT/DESIGN), `detect` (65 reglas: 33 «slop» y 32 de calidad), `shot`
    (capturas con Chrome), `live-server` (inyecta un script en la página), `concept-seed` y `serve-question`
    (abre un servidor local con la página de decisión), `font-fetch`, hooks que lanzan el detector en cada edición.
    Además, si inicias sesión, **sube tus `DESIGN.md` y tus críticas a su cuenta** (`crates/account/upload_notice.rs`)
    y puede generar imágenes con una clave de OpenAI si existe en el entorno.
  - **Riesgo medio**: binario de terceros descargado, con red, servidor local y subida opcional. Sin él, la skill
    tiene un modo previsto («Launcher unavailable»): se leen PRODUCT/DESIGN a mano y se siguen las referencias.
- **Prueba sobre el boceto** (reglas aplicadas a mano; el detector no se ha ejecutado):
  1. **Veredicto de especificidad** (`critique.md`, Assessment A): falla. Ver «Primero, lo importante».
  2. **Mundo como pegatina** (`mode-persuade.md`): el mundo del taller solo pone color; no estructura la página.
  3. **La apertura no demuestra nada propio** (`mode-persuade.md`: «la acción en su forma de trabajo» y «algo que
     solo este producto puede probar»): arriba hay un titular de categoría y un enlace «Pide precio». Lo único
     propio, el tablero de 29,99 € con sus cotas y el formulario de encimera, está en la segunda pantalla y en otra
     página.
  4. **`oversized-h1`**: el h1 de 8 palabras a 76 px ocupa tres líneas y deja la foto en y=743 px a 1440; a 390 la foto
     no aparece en la primera pantalla. La primera impresión es solo texto.
  5. **`craft-floor` / Refuse**: columnas iguales como estructura de página (6 bloques de pregunta iguales en dos filas
     de tres, 3 pasos, 5 usos en encimeras). Numeración 1-2-3: permitida (es secuencia real).
  6. **Detector, a mano**: `repeating-stripes-gradient` salta en los huecos «Foto pendiente» (`site.css:82`).
     Imagen: `taller.jpg` mide 800×242 y se pinta a 1216 px (×1,5; ×3 en retina): se ve blanda. Pasan: `cream-palette`,
     `ai-color-palette`, `kicker-above-heading`, `gradient-text`, `side-tab`, `overused-font` (Hepta Slab y
     Atkinson no están en su lista), `em-dash-overuse` (1), contraste y «superficies del navegador».
  7. **Fallo de método** (`new-work-world.md`, pasos 1, 4 y 5): `direccion.md` hizo bien la lista de siete
     candidatos, pero eligió la lectura literal (el propio taller), presentó **una sola dirección** y **una sola
     composición** (§4), sin retadoras ni tarjeta canon para que Daniel eligiera. Y la crítica final la hizo el
     mismo director (§13), cuando impeccable exige un evaluador aislado.
- **Veredicto**: **USAR** (ya está copiada en `megasl/.claude/skills/`, solo texto).
  - Paso 3 (dirección): `new-work-world.md` pasos 1-5 **a mano**: el jefe o un puesto distinto hace de «sorteo» y
    propone dos retadoras de otras familias; a Daniel se le presentan 1 dirección + 2 retadoras + canon.
  - Paso 4: `craft-floor.md` antes de cada cambio.
  - Paso 5 (crítica): el protocolo de `critique.md` con la rúbrica, en un subagente que no diseñó (encaja con la
    norma 11), y la lista de 65 reglas del detector (`crates/foundation/src/registry.rs`) como chequeo manual.
  - **No pedir el binario por ahora**: lo que detecta es mecánico y el boceto ya lo pasa. Si Daniel quiere probarlo
    más adelante: solo `detect --json` sobre el HTML, sin iniciar sesión, en este contenedor.

### A2. Leonxlnx/taste-skill (completo) y Leonxlnx/copy-taste
**taste-skill**
- **Qué hay** (`skills/taste-skill/`, 40 MB):
  - `SKILL.md` (381 líneas, «tasteskill 2.5.1», nombre `design-taste-frontend`) con un **hook `Stop`** en su cabecera
    que ejecuta `node gate.mjs` cada vez que el agente termina.
  - `references/` (22 ficheros): `sections.md` (planes de página por tipo de negocio; «place» = tienda o taller con
    puerta), `sections-library.md` (1.120 líneas), `layout-v4.md`, `copy*.md` (5), `photos.md`, `moments.md`,
    `motion.md`, `gate.md`, `cards.md`, efectos y escenas.
  - `assets/`: componentes `fx-*` (globo, mapa, precios…), fondos, efectos WebGL, iconos, «momentos», escenas,
    `layout/` con 10 héroes y `deal.mjs`/`check.mjs`, `starter.html`, `system.css/js` y **12 MB de fotos de banco**
    (`assets/photos/`).
  - `library/`: `palettes.json` (64 paletas por oficio) y `type.json` (39 parejas de letra, casi todas grotescas).
  - `scripts/` (12 Node, unas 18.000 líneas): `gate.mjs`, `consistency.mjs` (11.485 líneas), `copy-lint.mjs`,
    `photos.mjs`, `icons.mjs`, `shoot.mjs`, `perf.mjs`, `moments.mjs`, `effects.mjs`, `start.mjs`.
  - Fuera de la skill: `install.sh` (crea enlaces en `~/.claude/skills`), tests y ejemplos.
- **Datos**: MIT · último commit 27-11-2026 (952435f) · ~96.000★ (shields, 15-10-2026).
- **Método en 5 líneas**:
  1. El tipo de negocio lo decide todo (MEGA = «place»); se declara en metaetiquetas.
  2. Todo el texto primero (hoja de hechos, tarjeta de voz, presupuesto de recursos).
  3. La página se planifica en pantallas: una sección por pantalla, cada una de 1 o 2 pantallas de alto.
  4. **«Repartir, nunca elegir por gusto»**: paleta, letra, héroe, pie y «momentos» salen al azar de sus listas.
  5. Construir desde `starter.html` y no terminar hasta que `gate.mjs` diga `GATE: PASS` (navegador sin ventana a
     1440 y 390, comprobación de textos, hasta tres rondas).
- **Qué exige ejecutar y qué hace**: Node 22+ y Chrome.
  - `gate.mjs` y `consistency.mjs` lanzan Chrome sin ventana por CDP y sirven la página en 127.0.0.1; escriben en
    `.taste-skill/` del proyecto. `consistency.mjs` también descarga las URL que enlaza la página.
  - `photos.mjs` busca y **descarga fotos de Wikimedia Commons** (`commons.wikimedia.org/w/api.php`).
  - `icons.mjs` descarga iconos de marcas y los guarda en caché.
  - El hook `Stop` corre en **cada** cierre de turno si encuentra el script.
  - **Riesgo medio**: mucho código, red y un hook automático. La copia instalada ya lleva el hook retirado.
- **Prueba sobre el boceto** (lista de comprobación y plan «place», a mano):
  1. **Plan «place» por número de fotos** (`sections.md` §4): con menos de 8 fotos reales, «página corta»: 3 pantallas,
     máximo 2.700 px a 1440. La portada tiene 4 fotos reales (taller, corte, abuhardillado, exposición) y mide
     **6.631 px**. Señal clara: la página es demasiado larga para el material que hay.
  2. **«Nunca en un place»**: acordeones (preguntas de encimeras), la pareja botón relleno + botón de contorno
     (en cada bloque de acción), fotos con esquinas redondeadas (6 px), dirección y horario como «tira de datos»
     (columna derecha del héroe) y una cita que el negocio aún no ha aprobado (reseña «permiso por confirmar»).
  3. **Pliegue**: a 1440 la foto del taller queda cortada por el borde de la primera pantalla (`fold-cut`).
  4. **Repetición de acciones** (`action-repeat`): en la portada, el teléfono sale 5 veces, WhatsApp 8 y «Pide precio» 5.
  5. **Textos** (`copy-tells.md`): ver copy-taste, abajo.
  6. **Choques con nuestras normas**: su regla 9 prohíbe número de portal y teléfono real (nuestro teléfono es el
     rótulo); manda quitar las marcas «por confirmar» y usar fotos de banco; y su listón es figma.com y x.ai.
     Su biblioteca de paletas para «workshop» incluye `flour-terracotta` (#f6f1e7 + #a3472b): **el tic crema +
     terracota que `frontend-design` señala como lo más típico de una web hecha por IA**.
- **Veredicto**: **CONSULTAR**, no usar como método.
  - Sirven tres cosas: el plan «place» (cuántas fotos para cuánta página), la lista «Nunca en un place» y `photos.md`.
  - Descartar los scripts, el sorteo «sin gusto» (choca con «Daniel decide»), la regla 9 y las fotos de banco.

**copy-taste**
- **Qué hay**: `skills/copy-taste/SKILL.md` (173 líneas), `references/` (`tells.md`, `voices.md`, `pro-moves.md`),
  `scripts/slop-lint.js` (208 líneas), más `research/`, `analysis/` y 13 páginas de ejemplo con y sin la skill.
- **Datos**: MIT · un único commit, 07-11-2026 (8f1f602) · 16★ (shields, 28-11-2026). Muy joven.
- **Método en 5 líneas**:
  1. Hoja de hechos antes de escribir (qué es, para quién, qué hacen hoy en su lugar, palabras de clientes, cifras
     con fuente, un defecto, un enemigo); si falta, máximo seis preguntas.
  2. Elegir un registro de voz y rechazar el de serie (cálido, irónico, modesto).
  3. Dar forma a la página desde las preguntas del lector, no desde el esqueleto de IA (etiqueta, titular, entradilla,
     3-4 tarjetas).
  4. Presupuesto de recursos por página («desde [año]»: 1; despedida en el pie: 0; listas de tres: solo si son tres).
  5. Comprobar: linter, prueba del cambio de nombre, lector en frío (un subagente sin contexto) y leerlo en voz alta
     como el dueño en el mostrador.
- **Qué exige ejecutar**: `slop-lint.js` solo lee ficheros (`fs`, sin red). **Riesgo nulo**, pero **solo entiende
  inglés**: sus listas son en inglés, sobre texto en español no detecta casi nada.
- **Prueba sobre el boceto** (presupuesto y pruebas, a mano):
  - **Esqueleto de sección**: titular + entradilla gris + bloques iguales en 5 de las 7 secciones de las dos páginas
    («Lo que nos preguntáis…», «Cómo te damos precio», «Elige el material», «¿Para dónde es?», preguntas de encimeras).
  - **«Desde 1989» tres veces** en la portada (presupuesto 1), una de ellas como despedida del pie: «En Puente de
    Vallecas desde 1989» (presupuesto 0).
  - **Ritmo de tres**: «cortamos, canteamos y mecanizamos», «encimeras, puertas y cubrerradiadores», «cortan,
    cantean y montan», «Llama, escribe o mándanos una foto», «Llama, escribe o ven al almacén». Cada una es cierta;
    juntas suenan a fórmula (y la norma 4 de la oficina ya prohíbe las enumeraciones de tres).
  - **Prueba del cambio de nombre** con «cerrajería»: siguen valiendo «Lo que nos preguntáis en el mostrador»,
    «Cómo te damos precio», «Somos dos, y nos vas a conocer» y «Llama, escribe o ven». Aguantan como propios el h1
    (tablero, Puente de Vallecas) y «¿Cuánto cuesta un tablero de melamina blanca?».
  - Bien: sin palabras prohibidas, sin cifras inventadas, sin testimonios fabricados.
- **Veredicto**: **USAR** el método (ya copiada) en el paso 2 (textos) y en la crítica del paso 5: hoja de hechos,
  presupuesto de recursos, prueba del cambio de nombre y lector en frío. **No usar el linter** (inglés).

### A3. anthropics/skills → frontend-design
- **Qué hay**: `skills/frontend-design/SKILL.md` (71 líneas) y `LICENSE.txt`. Nada más: sin scripts, datos ni MCP.
  El resto del repo son otras skills (docx, pdf, pptx…) que no tocan esto.
- **Datos**: Apache-2.0 · último commit del repo 16-11-2026 (e4bb5d9) · ~183.000★ (shields, 22-10-2026).
- **Método en 5 líneas**:
  1. Anclar el diseño en el oficio: su materia, sus materiales y su lenguaje; abrir con lo más característico.
  2. Plan en dos pasadas: 4-6 colores con nombre y hex, letras y papeles, **composición comparada en maquetas ASCII**,
     principios.
  3. Revisar el plan: «si otro encargo parecido acabaría igual, cambia esa parte y di por qué».
  4. Gastar la audacia en un solo sitio; todo lo demás, callado.
  5. Criticar con capturas mientras se construye; antes de salir, «quitarse un accesorio» (Chanel).
- **Qué exige ejecutar**: nada. **Riesgo nulo.**
- **Prueba sobre el boceto**:
  - **Audacia repartida**: compiten el h1 de 76 px, el teléfono de 88 px, seis h2 de hasta 52 px y los precios de
    39,99 €, todos en la misma slab de 720-820. No hay nada callado que haga destacar lo importante.
  - **No abre con lo más característico**: abre con una frase de categoría; el tablero con cotas (lo más propio)
    está en la segunda pantalla.
  - **Paso 2-3 sin hacer**: `direccion.md` §4 describe una sola composición; no consta la comparación de maquetas ni
    la pregunta «¿otro encargo acabaría igual?». Si se hubiera hecho, habría salido la plantilla de comercio local.
  - **Su lista de cinco tics de IA no salta** (sin crema y terracota, sin negro con verde ácido, sin estilo periódico,
    sin kit de tarjetas, sin etiquetas en mayúsculas). Conclusión útil: la lista es necesaria, no suficiente. Aquí lo
    genérico está en la estructura de secciones, no en los cinco tics de superficie.
- **Veredicto**: **USAR** (ya copiada) en el paso 3 como **formato del plan** (paleta, letra, 2-3 maquetas ASCII
  comparadas, principios) y su revisión «¿otro encargo acabaría igual?». Es corta y no ejecuta nada. Por sí sola no
  basta para criticar: lo hace mejor impeccable.

### A4. nextlevelbuilder/ui-ux-pro-max-skill
- **Qué hay** (758 ficheros, 25 MB):
  - La skill `ui-ux-pro-max`: `SKILL.md` (243 líneas), `references/quick-reference.md` y `pro-rules.md`, `data/` con
    14 CSV (194 tipos de producto con su estilo, 194 paletas, 74 parejas de letra, 1.935 fuentes de Google, 141 reglas
    UX, 80 estilos, 35 patrones de landing, 23 CSV de tecnologías, `astro.csv` incluido) y `scripts/` en Python
    (`search.py`, `core.py` con búsqueda BM25, `design_system.py`, `preview.py`).
  - Seis skills más en `.claude/skills/`: `design` (logos con IA), `design-system`, `brand`, `ui-styling`
    (shadcn/Tailwind), `slides` y `banner-design`.
  - Una CLI de npm (`uipro`) para instalarlo, una galería y capturas.
- **Datos**: MIT · último commit 27-11-2026 (11ca2b3, v2.15.0) · ~151.000★ (shields, 17-11-2026).
- **Método en 5 líneas**:
  1. Sacar del encargo el tipo de producto, el público, palabras de estilo y la tecnología.
  2. `search.py "<tipo> <sector> <palabras>" --design-system`: cruza producto, estilo, paleta, landing y letra y
     devuelve un sistema con sus «antipatrones».
  3. Guardarlo como `design-system/<proyecto>/MASTER.md` con excepciones por página.
  4. Búsquedas por dominio (ux, color, letra…) y por tecnología (`--stack astro`).
  5. Antes de entregar, la lista de `pro-rules.md` (accesibilidad, toque, contraste, estados).
- **Qué exige ejecutar y qué hace**:
  - `search.py` y compañía: Python 3 de la biblioteca estándar, sin red; leen CSV y, con `--persist`/`--preview`,
    escriben ficheros. **Riesgo bajo.**
  - Las skills añadidas sí tienen riesgo: `design/scripts/logo/generate.py` **lee ficheros `.env`** (de la skill,
    `~/.claude/skills/.env` y `~/.claude/.env`) y llama a Gemini, Atlas Cloud, MuAPI y UberLLM;
    `design-system/scripts/fetch-background.py` descarga fotos de Pexels. Chocan con nuestra norma de secretos y
    con «fotos reales, sin banco».
- **Prueba sobre el boceto** (sus CSV leídos a mano, como haría `search.py`):
  - Nuestro oficio no está. Lo más cercano: «Hyperlocal Services» (verde esmeralda #059669 + naranja #EA580C,
    «Minimalism & Swiss + Vibrant & Block-based», obligatorio mapa y reservas, antipatrón «sin mapa, reseñas
    ocultas»), «Home Services» (azul confianza + naranja de seguridad) o «Construction» (gris + naranja + azul plano).
    **Es un generador de la plantilla de la categoría**: lo que queremos evitar.
  - Dato incómodo: la base del boceto (verde oscuro sobre verde muy claro) cae en la familia que el generador da para
    «negocio local». Este generador daría el boceto por bueno.
  - Su lista técnica detecta poco y ya conocido: fotos en JPG en vez de WebP/AVIF (`corte.jpg` pesa 718 KB), sin mapa
    incrustado (hay enlace «Cómo llegar»). Pasa: toques de 44 px o más, etiquetas visibles, contraste, foco.
  - No tiene ninguna regla contra el aspecto de plantilla. Sus estilos recomiendan Inter o Helvetica y tarjetas con
    radio de 16-24 px.
- **Veredicto**: **DESCARTAR** para dirección y crítica. Como mucho, **CONSULTAR** `data/stacks/astro.csv` y
  `ux-guidelines.csv` en el front; lo cubren mejor `web-design-guidelines` y `modern-web-guidance` (sección B).

### A5. Tabla comparativa
| | impeccable | taste-skill | copy-taste | frontend-design | ui-ux-pro-max |
|---|---|---|---|---|---|
| Estrellas · licencia | ~86k · Apache-2.0 | ~96k · MIT | 16 · MIT | ~183k (repo) · Apache-2.0 | ~151k · MIT |
| Último commit | 26-11-2026 | 27-11-2026 | 07-11-2026 (único) | 16-11-2026 | 27-11-2026 |
| Qué ejecuta | Binario Rust descargado (detector, capturas, servidor, cuenta) | Node + Chrome, 12 scripts, hook `Stop`, descargas de Wikimedia | Linter Node solo lectura (solo inglés) | Nada | Python local; extras con claves de API y Pexels |
| Riesgo | Medio (sin binario: nulo) | Medio | Nulo | Nulo | Bajo (núcleo) / alto (extras) |
| Método de dirección | **El mejor**: surco, 7 candidatos, retadoras + canon, elige el cliente | Sorteo «sin gusto»; plan por tipo de negocio | — (textos) | Plan corto con maquetas comparadas | Generador por categoría |
| Crítica anti-plantilla | **Sí**: juicio de especificidad aislado + rúbrica + 65 reglas | Lista «Nunca en un place», plan por fotos | Esqueleto de sección, presupuesto, cambio de nombre | Lista de 5 tics (no basta sola) | No |
| Qué detectó en el boceto | Mundo como pegatina, apertura sin prueba propia, h1 enorme, columnas iguales, foto blanda, una sola dirección | Página 2,5 veces más larga de lo que dan las fotos, acordeones, botón relleno + contorno, acciones repetidas | 5/7 secciones con el mismo esqueleto, «desde 1989» ×3, ritmo de tres | Audacia repartida, no abre con lo propio, sin comparar maquetas | Casi nada; avala el boceto |
| Choques con nuestras normas | Ninguno sin binario | Regla 9, fotos de banco, quitar «confirmar», sorteo | Ninguno | Ninguno | Claves en `.env`, fotos de banco |
| Veredicto | **USAR** | **CONSULTAR** | **USAR** (método) | **USAR** (formato del plan) | **DESCARTAR** |

### A6. Recomendación: combinación mínima y orden
No hace falta instalar nada nuevo: las tres que valen ya están copiadas como texto en `megasl/.claude/skills/`.
Lo que faltó fue **aplicar su método completo, con un crítico distinto del autor**.

1. **Textos, antes de diseñar (paso 2)**: `copy-taste`. Hoja de hechos de MEGA y tarjeta de voz; quitar el esqueleto
   «titular + entradilla + tres bloques», dejar un «desde 1989» y quitar la despedida del pie. Página más corta:
   solo las secciones con material verdadero.
2. **Dirección (paso 3)**: `impeccable` `new-work-world.md` pasos 1-5 a mano, con el formato de plan de
   `frontend-design` (paleta, letra, **2-3 maquetas ASCII comparadas**, principios y la pregunta «¿otro encargo acabaría
   igual?»). El mundo tiene que **estructurar** la página, no teñirla. A Daniel se le presentan **una dirección +
   dos retadoras + la tarjeta canon**, y elige él. Antes de enseñarlas, contrastar con el plan «place» de
   `taste-skill`: cuántas fotos reales hay manda en cuánto mide la página.
3. **Construcción (paso 4)**: `craft-floor.md` de impeccable antes de cada cambio.
4. **Crítica independiente (puerta de diseño)**: protocolo `critique.md` de impeccable en **un subagente que no ha
   diseñado**, con `critique-rubric.md`, el veredicto de especificidad y la prueba del cambio de nombre; como
   chequeo de apoyo, las 65 reglas del detector (lista en `registry.rs`), la lista «Nunca en un place» de
   taste-skill y los tics de `copy-tells.md`. Las pruebas de `anti-ai-slop.md` de Refero (sección B) cierran.
5. **Fuera**: ui-ux-pro-max entero, los scripts de taste-skill y el binario de impeccable (este último, solo si Daniel
   lo pide más adelante, y solo `detect`).

## B. Skills de detalle, movimiento y calidad del front (6 repositorios)

Evaluadas el 28-11-2026 leyendo cada repositorio por dentro. **No se ha ejecutado ningún script.**
Clones: `diseno/repos/` (los que ya había) y `evaluacion/repos-b/` (jakubkrehel/skills, refero_skill, web-uplift), en el scratchpad de la sesión.
Estrellas: la API de GitHub no responde desde esta sesión. Las cifras salen de rankings públicos fechados (skillleaderboard.com 26-11, trendshift.io 26-11, relatedrepos.com, designbookmark.com) y son aproximadas.
Prueba: reglas de cada skill aplicadas a mano al boceto del director de arte (`director-arte/boceto/` y sus capturas a 1440 y 390 px).

### Primero, lo importante
Daniel ve el boceto con pinta de plantilla. **Cinco de los seis repositorios no tocan ese problema**: revisan acabado, accesibilidad y código, y el boceto ya cumple casi todo eso. Ya usa las curvas de Emil (`--sal`, `--mueve`), el filete interior de las fotos de Jakub, cifras tabulares, `text-wrap: balance`, transiciones con la propiedad nombrada, `prefers-reduced-motion` y fotos con medidas. Solo Refero trata la dirección visual. Su catálogo es de pago y está lleno de webs de software. Lo más útil de Refero es gratis: sus pruebas contra el diseño genérico (`references/anti-ai-slop.md`).

### B1. emilkowalski/skills
- **Qué hay**: 21 skills, solo texto (`SKILL.md` y recetas). Para web: `emil-design-eng` (684 líneas, la principal), `animate`, `review-animations` (+`STANDARDS.md`), `improve-animations`, `find-animation-opportunities`, `remove-animations`, `choreograph`, `animation-performance`, `apple-design`, `break-ui` (+`CATALOG.md`), `mobile-native`, `learn-taste`, `prototype`, `pick-ui-library`, `ask-emil`. También hay skills de Expo, Swift y Sonner, que no nos sirven. Además, dos chuletas en la raíz. Sin MCP ni scripts.
- **Datos**: MIT · último commit 15-11-2026 (64eb3de) · ~59.800★.
- **Método**: antes de animar, cuatro preguntas. ¿Cuántas veces lo verá el usuario? ¿Para qué sirve? ¿Qué curva? ¿Cuánto dura? Si algo se ve cien veces al día, no se anima. La interfaz se mueve en menos de 300 ms, siempre con una curva de salida rápida («ease-out»). La revisión rechaza por defecto: la aprobación hay que ganársela.
- **Qué ejecuta**: nada. Solo las skills de Expo mandan `npx expo install`, y no las usamos. **Riesgo nulo.**
- **Prueba sobre el boceto**:
  - La cota roja que se dibuja al enfocar un campo dura 520 ms (`--t-trazo`). Supera el tope de 300 ms para interfaz: un formulario no es una pieza explicativa.
  - Hay hovers con movimiento sin la condición de ratón: la flecha de `.lista-productos a:hover .flecha` se desplaza también al tocar en el móvil. Falta envolverlos en `@media (hover: hover) and (pointer: fine)`.
  - Lo demás pasa: pulsación a `scale(0.97)` en 140 ms, curvas propias, reducción de movimiento y nada de `transition: all`.
- **Veredicto**: **USAR** `emil-design-eng` y `review-animations` en los pasos 4 y 5, cuando haya movimiento que revisar. Su valor está en frenar: en una web de almacén hay que animar poco. No aporta dirección visual.

### B2. vercel-labs/agent-skills → web-design-guidelines
- **Qué hay**: `SKILL.md` más `references/command.md`, unas 100 reglas fijadas a un commit de la fuente con su SHA-256 (lo he comprobado: coincide). El resto del repositorio es React, Vercel y despliegue: no nos sirve.
- **Datos**: no trae fichero LICENSE; el README dice MIT · último commit 20-11-2026 (5a37a63) · ~35.000★. La copia de `megasl/.claude/skills/` es idéntica más la nota de licencia.
- **Método**: lee los ficheros que le pasas, los compara con la lista de reglas y devuelve hallazgos breves en formato `fichero:línea`.
- **Qué ejecuta**: nada. Solo la sección «Updating» usa `curl` y `gh` para actualizar las reglas, y no hace falta. **Riesgo nulo.**
- **Prueba sobre el boceto** (`src-encimeras.html`, `src-index.html`):
  - `src-encimeras.html:424` y script `:517`: el botón «Enviar por la web» en realidad abre el programa de correo (`mailto:`). La etiqueta promete algo que no pasa.
  - `:416`: el campo «Teléfono o email» lleva `autocomplete="tel"` y `type="text"`. El autocompletado nunca ofrecerá el email.
  - `:340-384`: los ejemplos de dentro de los campos («240», «120», «62») parecen medidas ya escritas. En la captura del error se ve «240» en el campo mientras el aviso pide el largo.
  - `:520`: «Copia el texto» copia sin avisar. Falta un mensaje que se vea y que se anuncie a los lectores de pantalla (`aria-live`).
  - Teléfonos dentro del texto (`src-index.html`, duda «¿Tengo que pedir cita?»): sin espacios de no separación, el número puede partirse entre dos líneas. Las marcas («Maderas Eugenio García», «Holz-Her») no llevan `translate="no"`.
  - Pasan: medidas e `fetchpriority` en las imágenes, `scroll-padding-top` con la cabecera fija, foco visible, precarga de fuentes y movimiento reducido.
  - Dos reglas no valen para nosotros: «Title Case» (es una norma del inglés) y «evita la primera persona» (choca con la voz «Somos dos»).
- **Veredicto**: **USAR** en el paso 5 como lista de revisión del código. Barata y concreta. No aporta dirección visual.

### B3. jakubkrehel/skills y jakubkrehel/make-interfaces-feel-better
- **Qué hay**:
  - `skills`: 16 skills de texto, cada una con sus referencias. `better-interface` coordina siete especialistas en un solo informe ordenado por gravedad: `better-accessibility`, `better-layout`, `better-writing`, `better-typography`, `better-colors`, `better-ui` y `better-motion`. Además: `interface-review` (revisa los cambios), `break`, `state-machine`, `variant`, `build-design`, `explain-interface`, `afk` y `upskill`.
  - `make-interfaces-feel-better`: una sola skill con 19 reglas de acabado (radios concéntricos, alineación óptica, sombras, filete en fotos, cifras tabulares, pulsación…). Es la versión anterior y resumida de `better-ui`, `better-typography` y `better-motion`.
- **Datos**: las dos MIT · `skills` 18-11-2026 (672ae44), ~12.700★ · `make-interfaces-feel-better` 17-11-2026 (6d9f2f1), ~4.200★.
- **Método**: primero evidencia y después gusto. Cada hallazgo cita `fichero:línea` y muestra el código actual. Hay una lista de fallos que cuentan como graves siempre. Si hay varias soluciones, se prefiere la más barata: borrar antes que añadir. Un estilo que solo no te gusta no cuenta como hallazgo.
- **Qué ejecuta**: casi nada.
  - `explain-interface` descarga una URL con `curl` para estudiarla.
  - `afk` trabaja solo durante horas: crea una rama y hace commits locales. **No usar**: va contra la norma de que el jefe hace los commits.
  - `upskill` crea hooks y automatizaciones: **no usar**.
  - Riesgo bajo si nos quedamos con las `better-*`.
- **Prueba sobre el boceto**:
  - **Contraste de bordes**: el borde de los campos (`#B9C4BE` sobre `#FBFCFA`) da 1,74:1. El de las fichas de opción sin marcar (`--linea`) da 1,35:1. Para distinguir un control hace falta 3:1 (`better-colors/contrast.md`, «UI components 3:1»). En la captura, «Baño o lavabo» y «Placa» casi no se distinguen del fondo.
  - **Texto de ejemplo** (`#7A8580`): 3,71:1. Además se confunde con un valor ya escrito (`better-accessibility/forms.md`).
  - Las reglas de `make-interfaces-feel-better` ya se cumplen todas: no detecta nada nuevo.
- **Veredicto**: **USAR** `jakubkrehel/skills` en el paso 5, sobre todo `better-accessibility`, `better-colors` y `better-typography`. Con eso, `make-interfaces-feel-better` sobra: es el mismo autor, más antigua y ya está aplicada. Falta copiar las `better-*`; `better-interface` necesita las siete para funcionar. No aporta dirección visual.

### B4. referodesign/refero_skill (con el MCP de Refero)
- **Qué hay**: una skill (`skills/refero-design/SKILL.md`, 540 líneas) con 10 referencias: `anti-ai-slop.md`, `typography.md`, `color.md`, `motion.md`, `craft-details.md`, `copywriting.md`, `icons.md`, `visual-workflow.md`, `example-workflow.md` y `mcp-tools.md`. Se conecta a un MCP remoto (`.mcp.json` → `https://api.refero.design/mcp`, con inicio de sesión de Refero). Hay manifiestos para Claude, Codex, Cursor y Gemini, y `scripts/check-release`.
- **Datos**: MIT · último commit 25-11-2026 (89174b8, v1.0.4) · ~360★ (octubre).
- **Qué ofrece el MCP**: tres capas de búsqueda.
  - *Styles*: fichas escritas a partir de webs reales, con tesis visual, tokens, tipografía, composición, ritmo de secciones, tratamiento de imagen y reglas de sí/no.
  - *Screens*: unas 145.000 pantallas web e iOS.
  - *Flows*: unos 6.000 recorridos paso a paso.
  - Herramientas: `refero_search_styles`/`get_style`, `search_screens`/`get_screen`/`get_similar_screens`/`get_screen_image`, `search_flows`/`get_flow`.
  - Cobertura declarada: webs de marketing, precios, SaaS y sitios editoriales. No menciona comercios ni oficios de barrio.
- **¿Es de pago?** **Sí.** El plan gratis no incluye el MCP. Pro cuesta 10 $/mes en pago anual (120 $/año; 72 $ con la oferta de Black Friday de hoy). También hay Lifetime, unos 250 € de una vez. El límite es de 8.000 llamadas al mes por usuario. Las condiciones prohíben volcar el catálogo a un archivo propio. Fuentes: refero.design/pricing y doc.refero.design/mcp/getting-started, consultadas el 28-11-2026.
- **Método**: investigar siempre antes de diseñar. Se fija una dirección con tres a cinco referencias y una manda: no se hace una media de todas. Cada decisión queda anotada en un registro con su origen. Antes de entregar se compara el resultado con la referencia elegida.
- **Qué ejecuta**:
  - `scripts/check-release` es un validador en Python de los propios manifiestos. Solo lee ficheros y no toca la red. No hace falta.
  - El riesgo real está en el texto: la descripción de la skill se proclama «skill principal por defecto» y pide que se prefiera a cualquier otra de diseño. Instalada tal cual, desplazaría a `frontend-design` e `impeccable`.
  - **No instalar entera.**
- **Prueba sobre el boceto** (pruebas de `anti-ai-slop.md`, sin MCP):
  - **Prueba de la imagen**: a 1440 px la foto del taller asoma solo unos 160 px al final de la primera pantalla. A 390 px no aparece. La portada funciona igual sin ella, así que la imagen es demasiado débil: o manda o sobra.
  - **Prueba de la identidad o «editorial»**: cambia «Maderas Eugenio García» por una fontanería y la portada sigue siendo creíble. Titular grande, fondo verde claro, teléfono y dos botones: nada es solo de MEGA.
  - **Prueba de la marca**: si quitas la barra de navegación, la marca desaparece. Solo queda el nombre en texto arriba a la izquierda.
  - **Composición segura**: la cabecera de Encimeras es «texto a la izquierda, foto a la derecha», el patrón que la guía pone como ejemplo de genérico. Lo mismo pasa con la rejilla de tres preguntas iguales, los pasos 1-2-3 y las dos columnas de foto iguales.
  - **Prueba del texto**: la portada tiene siete preguntas, dos caminos, tres pasos y el bloque de las personas. Recortar un 30 % probablemente la mejora.
  - Esto coincide con lo que siente Daniel y con lo que ya marca `frontend-design`.
- **Veredicto**: **CONSULTAR** `references/anti-ai-slop.md` y el método de «una referencia manda, sin hacer media» en el paso 3 (dirección), como prueba al final de cada propuesta. **DESCARTAR el MCP por ahora**: cuesta dinero, el catálogo es de software y marketing, no de oficios, y nuestras referencias ya están en `referencias-diseno.md`. Si Daniel quiere probarlo, basta un mes de Pro para un único trabajo de investigación de estilos.

### B5. GoogleChrome/modern-web-guidance
- **Qué hay**: `skills/modern-web-guidance/SKILL.md` más 211 guías en `guides/` (accesibilidad, CSS, formularios, rendimiento, `ui-behaviors`, `visual-design`, seguridad…) y una skill de extensiones de Chrome que no nos sirve. Hay manifiestos para siete agentes y `policies/*.toml`. **El programa que la skill manda ejecutar (`modern-web.mjs`) no está en el repositorio**: se descarga de npm en cada uso.
- **Datos**: Apache-2.0 · último commit 23-11-2026 (2b4aa13, v1.0.2) · ~26.200★ · la mantienen los equipos de Chrome, Edge, Firefox y MDN.
- **Método**: antes de escribir HTML, CSS o JS, buscar la guía del caso (`search`), leerla (`retrieve`) y aplicar la solución nativa del navegador con su alternativa para navegadores antiguos. Al final, citar qué guía se usó.
- **Qué ejecuta**:
  - `npx -y modern-web-guidance@latest search|retrieve|legacy-scan`: descarga de npm la última versión, sin fijar, y la ejecuta. Es código que no está en el repositorio y no se puede revisar antes.
  - **Riesgo medio** (cadena de suministro).
  - La descripción de la copia instalada dice «MANDATORY: Execute FIRST» en toda tarea de HTML o CSS: el agente intentará lanzar `npx` cada vez.
  - Las guías, leídas a mano, no tienen riesgo.
- **Prueba sobre el boceto** (guías leídas a mano):
  - `visual-design/visually-stable-font-fallbacks.md`: falta `font-size-adjust`. Con `font-display: swap`, el h1 de 76 px salta al cambiar de Rockwell/Georgia a Hepta Slab, y eso mueve la página (CLS).
  - `accessibility/accessible-error-announcement.md` y `forms/validate-input-after-interaction.md`: el aviso «Pon el largo del primer tramo…» no se presenta como error. El icono va oculto sin texto alternativo («Error»). Además falta `aria-invalid="false"` de partida. Lo bueno: el foco ya va al campo con error.
  - Formulario sin `action` (`src-encimeras.html:296`): si falla el JavaScript, no envía nada.
  - Idea útil para Astro: `ui-behaviors/cross-document-transitions.md`, una transición nativa entre páginas, condicionada a `prefers-reduced-motion`.
- **Veredicto**: **CONSULTAR** las guías a mano en el paso 4 (front en Astro), sobre todo formularios, accesibilidad, rendimiento y tipografía. **No ejecutar `npx`** sin permiso explícito de Daniel. Si se permite, fijar la versión en vez de usar `@latest`.

### B6. PaulKinlan/web-uplift
- **Qué hay**: no es una skill de texto. Es una herramienta Node (v0.5.0).
  - Una skill `web-audit` de 731 líneas y `knowledge/principles.json` con 17 principios: los cinco de Una Kravets más dimensiones de Lighthouse, seguridad, resiliencia y otros.
  - Unos 20 módulos que manejan Chrome directamente por CDP: capturas, trazas, red, memoria, axe y una vista sin JavaScript.
  - Un `fixer/` que corrige y vuelve a auditar, un `runner/` que lanza agentes sin supervisión, un servidor MCP local (`mcp/skills-server.mjs`, que solo sirve el texto de la skill) y un instalador (`npx web-uplift@latest install`) que escribe ficheros en el proyecto.
  - Unos 23 MB de evidencias de ejemplo.
- **Datos**: Apache-2.0 · último commit 28-11-2026 (9d305b4) · 11★ · nacido en noviembre de 2026.
- **Método**: el modelo hace de auditor. Recoge evidencias del navegador, puntúa seis resultados de 0 a 100 y entrega las tres tareas prioritarias. Con el código fuente delante, corrige y repite hasta que suba la nota.
- **Qué ejecuta y riesgo**: **alto para nosotros**.
  - Necesita Node 20, Chrome, ffmpeg y red, y la web servida en una URL.
  - Su `.claude/settings.json` trae un hook `SessionStart` (`bd prime`), además de hooks de git de «beads» y hooks de Codex.
  - El lanzador sin supervisión arranca agentes con `--dangerously-skip-permissions` o `--yolo` en varios CLI. Para Claude usa una lista de permisos acotada, y el modo de corrección exige declarar un aislamiento.
  - Instalarlo mete un sistema ajeno en el repositorio.
- **Prueba sobre el boceto** (solo leyendo principios; sin URL no se puede ejecutar):
  - `be-resilient`: el pedido de encimera no funciona sin JavaScript (formulario sin `action`).
  - `adapt-to-the-form-factor`: el teléfono de la cabecera se oculta por debajo de 1500 px (`site.css`, `.cab-tel`), así que tampoco se ve en un portátil de 1440. Choca con la idea del teléfono como rótulo.
  - `maximize-content-reduce-noise`: la portada repite «Pide precio» en la cabecera, el bloque principal, las preguntas y los pasos.
- **Veredicto**: **DESCARTAR** como herramienta: es joven, intrusiva, depende de Chrome y npm, y se solapa con modern-web-guidance más Lighthouse. **CONSULTAR** `knowledge/principles.json` como lista de capas en el paso 5. Se puede reconsiderar con la web ya publicada, dentro de un contenedor.

### Skills ya copiadas en `megasl/.claude/skills/`: cuáles sobran
| Skill | Decisión | Por qué |
|---|---|---|
| `emil-design-eng` | Se queda | Criterio de movimiento y acabado; la usa el paso 4. |
| `review-animations` | Se queda | Revisión estricta del poco movimiento que tendremos. |
| `web-design-guidelines` | Se queda | Lista de revisión del código en el paso 5; texto puro. |
| `learn-taste` | Se queda | Convierte las correcciones de Daniel en reglas escritas; es justo lo que necesitamos tras un 1/10. |
| `break-ui` | Se queda (opcional) | Útil para el formulario de encimeras con datos extremos. Pinta un conmutador de demo en la interfaz: usar solo en el boceto. |
| `modern-web-guidance` | Se queda, con aviso | Las 211 guías valen. Su `SKILL.md` exige `npx` en cada tarea: hasta que Daniel decida, leer `guides/` a mano e ignorar el paso de `npx`. |
| `animate` | **Sobra** | La web tendrá uno o dos momentos de movimiento. Lo que necesita está en `emil-design-eng`, y `animate` empuja a construir animación. |
| `remove-animations` | **Sobra** | El boceto casi no tiene animación que quitar. `review-animations` ya frena lo que sobre. |
| `mobile-native` | **Sobra** | Está pensada para que una app web parezca instalada: 100vh, pull-to-refresh, carruseles, barra de estado. La única regla que nos sirve (hover solo con ratón) ya está en `emil-design-eng`, y su base (`overscroll-behavior: none`) no conviene en una web de lectura. |
| `make-interfaces-feel-better` | **Sobra** | El boceto ya cumple sus 19 reglas. La sustituye `jakubkrehel/skills` (`better-accessibility`, `better-colors`, `better-typography`), que sí encuentra fallos reales. |

**Para la dirección visual (lo que pide Daniel)**, ninguna de estas seis basta. El trabajo sigue en `frontend-design` e `impeccable` (sección A), y las pruebas de `anti-ai-slop.md` de Refero sirven como control final de cada propuesta.
