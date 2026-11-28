# Panel R2 · Crítica de detalle de interfaz, en frío (portada A2 «El material»)

Fecha: 28-11-2026. Objeto: `diseno/salto/A2/index.html`, contrastado con su sistema (`jerarquia.md`) y con `gusto-daniel.md`.
Skills aplicadas: better-typography, better-colors y better-accessibility (con su escala de gravedad: HIGH, MEDIUM y LOW), emil-design-eng (tablas Antes/Después) y web-design-guidelines (Vercel).
Método: Chromium headless (Playwright) sobre `file://`. Medí a 320, 390, 768, 1024, 1440 y 2560. Además hice un barrido de anchos de 320 a 2560 (cada 5 px hasta 1300 y cada 40 px después), probé 16 tamaños de pantalla para ver qué queda en la primera vista, recorrí la página con el teclado, abrí el menú del móvil, probé con `reduced-motion` y con el texto al 200 %, y medí los píxeles que hay debajo del pie de foto. Los scripts están en el scratchpad de la sesión; no ejecuté ningún script de las skills.

## Veredicto: **PASA** (no hay ningún HIGH; hay 7 MEDIUM)

Ninguna de las tres skills con escala encuentra un HIGH: ningún texto falla el contraste, no hay controles sin nombre ni foco invisible, todo se puede hacer con el teclado, el movimiento respeta `reduced-motion` y no hay pérdidas a 320 px. El sistema se cumple de verdad: solo hay tres tamaños, la mayúscula de la entrada está alineada al píxel y el ritmo vertical va en múltiplos de 8. Aun así, hay siete MEDIUM que conviene cerrar antes de enseñárselo a Daniel. El más grave toca la tesis de la página: **el canto, que es «el material», se ve ampliado (borroso) en pantallas retina y en tableta**.

## Lo que está bien, medido
- **Escala:** a 1440 solo hay 14/20, 20/28 y 52/56 (y 20/20 en el texto del botón). A 390 hay 14/20, 18/28 y 34/40. Todo va en peso 400 y en una sola familia. La L lleva −0,02 em de espaciado, `balance` en los titulares y `pretty` en el texto M. Coincide con `jerarquia.md`.
- **Alineación por la mayúscula** a 1440: la parte alta de la «M» del H1 y la de la «T» del texto M caen en la **misma fila de píxeles** (la 18 del recorte).
- **Ritmo** a 1440: 40, 40 y 40 en la entrada, 48 entre los grupos de la estantería y 128 entre bloques. A 390: 24, 16, 24, 32, 40 y 72. Todo son múltiplos de 8.
- **Medida:** la entrada tiene 53 caracteres por línea y Profesionales 71 (dentro de 60–75). En el móvil hay entre 30 y 40, que es lo esperable.
- **Signos españoles:** ¿?, «», ×, coma decimal (29,99 y 4,3) y espacio duro entre cifra y unidad (`29,99 €`, `15 mm`, `bus 141`, `915 510 262`). «M-30» no se parte. No aparece `...` ni comillas rectas en el texto que se ve.
- **Contraste**, en WCAG 2 y APCA: tinta sobre blanco 14,35:1 (Lc 95,6), pardo sobre blanco 5,96:1 (Lc 75,5), botón 14,35:1 (Lc −97,5) y selección 10,93:1 (Lc 78,8). El pie de foto sobre el canto, en el peor píxel de la foto, da 6,15:1 (Lc −80,6) a 1440 y 2560 y entre 8,1 y 8,7:1 en el móvil y la tableta.
- **Foco:** las 36 paradas del tabulador tienen un anillo de 2 px en tinta (14,35:1) con 3 px de separación; en las baldas va por dentro (−2 px). El salto «Ir al contenido» es la primera parada y lleva el foco a «Pide precio». No hay cabecera pegajosa que tape nada.
- **Menú del móvil:** se abre con Enter, `aria-expanded` cambia de `false` a `true`, el tabulador entra en orden en los 9 enlaces (de 350×44 cada uno), Escape lo cierra y devuelve el foco a «Menú», y elegir un enlace también lo cierra.
- **Pulsado:** `scale(.97)` en 160 ms con `cubic-bezier(.23,1,.32,1)`, que es exactamente la receta de Emil. Los efectos de pasar el ratón van dentro de `(hover:hover) and (pointer:fine)`. No hay ningún `transition: all`.
- **Movimiento:** el velo espera a que la foto esté decodificada (con 800 ms de retraso de red se queda en 0,4 hasta que la foto está lista y luego se va en unos 1,5 s). Con `reduce` no hay velo y el desplazamiento suave pasa a `auto`.
- **Solapes y desbordes:** ninguno en todo el barrido de 320 a 2560 ni en los cortes 760/761, 960/961 y 1180/1181. A 320 la marca baja a dos líneas (40 px) sin pisar nada.
- **Peso de la página:** unos 437 KB a 1440 (HTML 28 KB, letra 28,6 KB, canto 341 KB y taller 39 KB) y unos 136 KB a 390. El elemento LCP es siempre la imagen del canto, con `fetchpriority="high"`, sin carga diferida y con el marco de altura fija, así que no hay salto de maquetación.

## Hallazgos (por gravedad)

### MEDIUM
| # | Zona | Medido | Por qué (skill) |
|---|---|---|---|
| M1 | Canto (`picture`, imagen LCP) | Se amplía con `cover`: **×1,23 a 1440@2x** (pide 2880×920 y recibe 2333×757), **×1,48 a 768@2x** (iPad, que muestra un recorte del 44 % del ancho), ×1,23 a 768@1x y ×1,10 a 2560@1x. A 1440@1x baja 2333w (341 KB) porque no hay ninguna variante entre 1400 y 2333. | Vercel (Imágenes). Es la foto que sostiene la tesis «el material»: borrosa en un Mac o un iPad, justo donde Daniel la mirará. |
| M2 | Texto grande (200 %, Android y lectores con la letra aumentada) | A 390 px con la raíz al 200 %, la página mide **429 px de ancho (39 px de scroll horizontal)**. Se salen «Cubrerradiadores» (284 en una columna de 242), «armariosmadrid.online.» (389 en 310), «carpintero» en la L (328 en 310) y el pie. | better-typography (`overflow-wrap` donde una palabra o URL puede escapar) y better-accessibility 1.4.4 y 1.4.10. No es HIGH porque no se pierde texto, pero obliga a desplazarse en horizontal. |
| M3 | Primera vista en tableta y portátil de 768 de alto | El rótulo «Lo montas tú» **no asoma** a 1024×768 (su borde superior cae en 778) ni a 768×1024 (en 1084). Tampoco a 360×640 ni a 375×667. Sí asoma a 1280×720, 1366×768, 1440×900 y 1920×1080. | Es una promesa del propio sistema (`jerarquia.md` §1). La consulta para pantallas bajas corta en 47,5 em (760 px) y por 8 px deja fuera los 768; entre 761 y 1180 la cabecera ocupa dos filas (116 px). |
| M4 | Reseña a ≥ 2000 px | A 2560 la reseña tiene **96 caracteres por línea** y su origen 115. La foto mide 1437×958 y la reseña queda arriba, con unos 850 px vacíos debajo. | better-typography: tope de medida de 60–75. Al blockquote le falta `.medida`. |
| M5 | Baldas y enlaces en pantallas táctiles | Al pulsar una balda no cambia nada: `:active` está activo, pero el fondo sigue en `rgba(0,0,0,0)` y la transformación en `none`. El resaltado del toque está anulado (`tap-highlight: transparent`) y el efecto al pasar solo existe con ratón. | Emil: cualquier elemento pulsable responde al pulsarlo. Vercel: el estado interactivo debe dar más contraste. En el móvil, las baldas son la navegación principal y no dan ninguna respuesta al dedo. |
| M6 | Al pasar el ratón por «Pide precio» con contorno (cabecera) | El subrayado interior en chapa sobre blanco da **1,31:1 (Lc 14,5)**: no se ve (comprobado en captura). Sobre el botón relleno da 10,9:1 y sí funciona. | Vercel: el paso del ratón debe subir el contraste. Emil: un estado que no se percibe es lo mismo que no tenerlo. |
| M7 | Interlínea del botón | `.boton { line-height: 1.25rem }`, en rem. En el móvil queda 18/20 (1,11). | better-typography, apartado «Measured»: la interlínea va sin unidad. No rompe nada hoy (una sola línea con `nowrap`), pero se sale del sistema. |

### LOW
| # | Zona | Medido | Por qué |
|---|---|---|---|
| L1 | Móvil sin landmark de navegación | El `nav` está en `display:none` y `#menu-movil` es un `div`: hay 0 landmarks de navegación visibles en el móvil. | better-accessibility (estructura). Quien usa lector de pantalla en el móvil no puede saltar a «navegación». |
| L2 | El botón «Menú» no cambia a la vista | Abierto y cerrado se ve igual (subrayado al 55 %). | Para quien ve la pantalla, el estado solo lo da el menú que aparece. |
| L3 | Comilla colgada | La «E» de la reseña empieza 3 px a la derecha de las líneas siguientes: la sangría es de −9 px (−0,45 em) y la «« » mide 12 px. Además, `hanging-punctuation: first` se suma a la sangría en Safari, lo que podría colgarla dos veces (**no verificado**, no hay WebKit). | better-typography, detalle. |
| L4 | Flecha de la balda con `reduce` | La transición de `translateX(4px)` sigue activa con `prefers-reduced-motion: reduce`. | better-accessibility: los movimientos van dentro de `no-preference`. Es mínimo, pero es desplazamiento. |
| L5 | Velo de entrada | Dura 1,6 s con una curva *ease-in-out* `(.45,0,.25,1)`. El canto se ve al 60 % de luz durante el primer segundo después del LCP. | Emil: lo que entra va con *ease-out*. Es decorativo y sale una sola vez, así que se admite, pero retrasa la foto tal como es. |
| L6 | Objetivos de escritorio | Los enlaces del menú miden 21 px de alto y los del pie 20 px. Cumplen 2.5.8 por la excepción de separación (paso de 28 px), pero están lejos de los 40 px recomendados. En el móvil, «Escríbenos por WhatsApp» y «Mándanos tu despiece» miden **28 px** de alto y la marca 20 px. | better-accessibility (orientativo). El WhatsApp es la segunda acción de la portada. |
| L7 | Retícula: dos ejes cercanos | La entrada y el dato de las baldas empiezan en la columna 7 (x 732 a 1440), y la reseña en la 8 (x 847). Hay 115 px entre dos ejes verticales que casi coinciden. | Retícula fina («Huguet»): un tercer borde que no repite ningún otro. |
| L8 | Viuda | «armariosmadrid.online.» se queda sola en la última línea de su dato desde 320 hasta 1440. | better-typography (`pretty` no puede con una URL). |
| L9 | Cifras | En la entrada pone «Tablero de 2440 × 1220» sin unidad, y en la balda «2440 × 1220 mm». | Coherencia: la misma cifra se escribe igual en toda la página. |
| L10 | Colores sueltos | `#b49a7c` (fondo del marco), `#1d1813` (velo) y `rgba(38,33,28,.74)` (que es la tinta) van escritos a mano y no como variables. | better-colors: si ya existe la variable, se usa. |
| L11 | Nombre accesible de las baldas | El nombre de cada enlace es la balda entera (más de 80 caracteres en «Corte y canteado»). En Armarios, «(se abre nuestra web…)» hace pensar en una pestaña nueva y no lo es. | Lector de pantalla: verboso. «se abre» → «en nuestra web». |

### No verificado
Safari/WebKit (comilla colgada), el salto de maquetación al cambiar de Georgia a Wittgenstein con red real (no hay `size-adjust` en la letra de reserva), dispositivos reales y lectura con VoiceOver o NVDA.

## Arreglos priorizados (una línea: zona, valor actual → propuesto)
1. **Canto, srcset de escritorio:** `1400w, 2333w` → `1600w, 2400w, 2880w` en AVIF con WebP de reserva. A 1440@2x pasa de ×1,23 a ≤ ×1,0 y a 1440@1x baja de 341 KB a unos 120 KB.
2. **Canto en tableta:** la fuente 4:3 del móvil `max-width: 47.5em` → `max-width: 60em`, con una variante de 1600w. A 768@2x pasa de ×1,48 y un 44 % visible a ≤ ×1,0 y el encuadre completo (el marco de 768×560 ya es 1,37:1).
3. **Texto grande:** `body` sin cortes → `overflow-wrap: break-word; hyphens: auto` (`lang="es"` ya está puesto). A 390 con el texto al 200 % pasa de 429 a 390 px de ancho.
4. **Primera vista en pantallas bajas:** `@media (max-height: 47.5em)` → `(max-height: 50em)`. A 1024×768 el rótulo queda en unos 755 px, dentro de la pantalla.
5. **Primera vista en tableta vertical (761–960):** altura del canto `clamp(360px, 100svh − 440px, 560px)` → `clamp(320px, 100svh − 600px, 560px)`. A 768×1024 el rótulo pasa de 1125 a unos 989 px.
6. **Reseña a ≥ 2000 px:** `.gente blockquote` y `.resena > p` sin tope → `max-width: var(--medida)`. Baja de 96 a unos 60 caracteres por línea.
7. **Pulsar una balda:** sin `:active` → `.balda:active { background: color-mix(in srgb, var(--chapa) 35%, transparent) }`, fuera de la consulta `hover`.
8. **Pasar el ratón por el botón con contorno:** subrayado chapa 1,31:1 → `.boton.claro:hover { box-shadow: inset 0 -2px 0 var(--tinta) }` (14,35:1).
9. **Interlínea del botón:** `line-height: 1.25rem` → `line-height: 1` más `min-height: 44px` (que ya tiene).
10. **Menú del móvil:** `<div class="menu-movil">` → `<nav class="menu-movil" aria-label="Principal">`. Con el menú abierto, que el subrayado de «Menú» pase de 55 % a `currentColor` (`[aria-expanded=true]`).
11. **Acciones secundarias en el móvil:** WhatsApp y «Mándanos tu despiece» pasan de 28 px de alto → `display:inline-flex; min-height:44px; align-items:center`.
12. **Comilla colgada:** `text-indent: -.45em` y `hanging-punctuation: first` → solo `text-indent: -.6em` (los 12 px medidos), quitando `hanging-punctuation`.
13. **Flecha con `reduce`:** su transición pasa de estar siempre activa → dentro de `@media (prefers-reduced-motion: no-preference)`.
14. **Velo:** `1.6s cubic-bezier(.45,0,.25,1)` → `1s cubic-bezier(.23,1,.32,1)`.
15. **Enlaces del menú y del pie en escritorio:** 20–21 px → `padding-block: 10px` y el margen negativo equivalente (unos 41 px de objetivo sin cambio visual).
16. **Reseña en la retícula:** columnas 8–12 → 7–12 con la foto en 1–6 (un solo eje en la columna 7), o se deja como decisión consciente.
17. **Coherencia y variables:** la entrada pasa de «2440 × 1220» a «2440 × 1220 mm», y `#b49a7c`, `#1d1813` y `rgba(38,33,28,.74)` pasan a variables (`color-mix(in srgb, var(--tinta) 74%, transparent)`).
