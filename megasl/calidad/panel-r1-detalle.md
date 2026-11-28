# Panel R1 · Crítica de detalle de interfaz (en frío) — Portada A2 «El material»

28-11-2026 · Crítico de detalle (no he diseñado esto). Reglas: better-typography, better-colors y better-accessibility (Jakub Krehel), emil-design-eng (Emil Kowalski) y web-design-guidelines (Vercel, `references/command.md` local, SHA-256 verificado `d246b026…`).
Objeto: `megasl/diseno/salto/A2/index.html` contra su propio sistema (`jerarquia.md`: 3 tamaños, 1 peso, retícula de 12 columnas, ritmo de 8 px) y contra `diseno/gusto-daniel.md`.
Método: Chromium (Playwright) a 320, 390 (2x y 3x), 768, 1024, 1440 (1x y 2x), 1920 y 2560. Medí estilos calculados, cajas, líneas base, caracteres por línea, objetivos táctiles, estados (hover, active, focus y tap), el menú móvil, reduced-motion, el velo con la imagen lenta, la CLS con la fuente lenta, el `currentSrc` de cada imagen y sus bytes. El contraste lo calculé con WCAG 2 y APCA. No ejecuté ningún script de las skills.

**Veredicto: Block, por un HIGH (a 320 px los botones de la cabecera tapan el nombre).** El resto es pulido de nivel alto. El sistema se cumple de verdad en lo grande: solo hay 14, 20 y 52 px (y 14, 18 y 34 en móvil), todo en peso 400; todas las piezas caen en las columnas 1, 4, 7 y 10, y el contraste base es excelente. Los fallos están en los milímetros: la alineación entre el titular y el texto no es la que dice la memoria, el ritmo de 8 px no sobrevive a las interlíneas, falta tope de medida en pantallas anchas, las imágenes van mal dimensionadas, los objetivos táctiles del móvil son pequeños y el único movimiento se pierde con una red lenta.

---

## 1. Tipografía (medido)

| Sev. | Zona | Medido | Por qué |
|---|---|---|---|
| MEDIUM | `.entrada`, `.oficio`, `.cierre` (titular L + texto M a la derecha) | La memoria (vuelta 3) dice «alineé por la primera línea base». A 1440 no está alineado ni por la línea base ni por la altura de mayúscula: la base del H1 cae en y=165,6 y la del párrafo en y=148,6 (**17 px de diferencia**); la mayúscula del H1 empieza en y=129,2 y la del párrafo en y=134,6 (**5,4 px**). Pasa lo mismo a 1024 y en los tres bloques. La foto de «La gente» sí cuadra con la mayúscula del titular (0,6 px). | Que dos columnas «casi» se alineen se ve como un error. Con 5 px cuelga torcido. |
| MEDIUM | `.dch` y `.balda .dato`, sin tope de medida | 70–73 caracteres por línea a 1440 (bien). **95 a 1920 y 131–132 a 2560** (`.oficio p`, `.entrada p` y la balda «Encimeras», con 96). `.razon` llega a **151** caracteres por línea a 1440 y la fuente de la reseña, a 97. | La medida tiene que quedar entre 60 y 75 caracteres (skill, valor exacto). |
| MEDIUM | Interlíneas frente al «ritmo de 8 px» | S 14/19,6, M móvil 18/25,2, L 52/56,16 y L móvil 34/36,72 dan cajas fraccionarias. La cabecera mide 81,59 px, el H1 empieza en y=121,59, «Lo montas tú» en 779,78 y «Te lo hacemos» en 1131,94. Ningún bloque cae en múltiplo de 8: el ritmo solo existe en los paddings. | La memoria promete un ritmo que el render no da, y las posiciones fraccionarias emborronan los filetes de 1 px a 1x. |
| MEDIUM | L en móvil, 34 px a 1,08 | «Quien te atiende… tablero.» ocupa 4 líneas a 390 (146,9 px) y «Dinos qué necesitas…» 3 líneas a 320. Con 1,08 en frases largas de varias líneas, los rasgos descendentes y ascendentes se rozan («después» y «corta»). | Los titulares van a 1,1–1,3. Un 1,08 solo vale para una o dos líneas. |
| MEDIUM | Todos los `font-size` en px y todos los `@media` en px | Medido: con `html{font-size:32px}`, `.t-m` sigue en 20 px. La página no respeta el tamaño de letra que el lector pone en el navegador. | better-typography pide `rem` en el cuerpo, y better-accessibility pide `em` en las media queries. |
| MEDIUM | Cifras: `body{font-variant-numeric: tabular-nums lining-nums}` | Inspeccioné Wittgenstein con fontTools: las cifras **ya son tabulares por defecto** (todas tienen 580 de avance), y la fuente **no tiene `lnum` ni `onum`**, así que la declaración entera no hace nada. La fuente sí tiene `pnum`, y en la prosa («desde 1989», «2440 × 1220», «29,99 €») se ven huecos en los «1». | Las cifras de la prosa van proporcionales, y las tabulares, solo en columnas que se comparan. La memoria («cifras tabulares… en toda la página») describe algo que no viene del CSS. |
| MEDIUM | Espacios duros (nbsp) en datos | **«M-30» se parte en «M-» y «30.»** en el pie a 1440 y a 768 (medido: la última línea es «30.»). Tampoco hay nbsp en «2440 × 1220», «29,99 €», «182 € + IVA», «10 mm», «15 mm», «915 510 262», «bus 141» ni «Mendívil 24». La fuente tiene U+00A0, pero **no tiene U+202F ni U+2011**: si se usan, tirarían de Georgia. | Una cifra y su unidad nunca se separan (Vercel y better-typography). |
| LOW | `.t-s` sin `text-wrap: pretty` | Hay viudas medidas: «canto.» en el pie de la foto a 390, «empezar.» en `.ayuda` a 320 y «Vallecas)» en el pie a 1440. `.t-m` sí lleva `pretty`. | Una palabra sola en la última línea. |
| LOW | Comilla de apertura de la reseña (`blockquote p::before`) | El «» de apertura mide 0,60 em (12 px a 20 px) y empuja la reseña 12 px a la derecha de la columna 7. | La comilla tiene que colgar fuera del margen para que la línea de texto quede alineada a la vista. |
| LOW | Botón: `line-height:1` sin recorte | Con ascendente 1,065 y descendente 0,435, las minúsculas quedan 0,065 em (1,3 px) por debajo del centro. | `text-box: trim-both cap alphabetic` (mejora progresiva). |
| LOW | `-webkit-font-smoothing` en `body`, sin `-moz-osx-font-smoothing`, y `text-rendering: optimizeLegibility` | Va una vez en la raíz, con los dos prefijos. `optimizeLegibility` no aporta nada (el `kern` ya está activo) y cuesta en páginas largas. | Skill: raíz y dos prefijos. |
| LOW | Marca sin `translate="no"` | Si Chrome traduce la página, «Maderas Eugenio García» sale como «Woods Eugenio García». | Vercel: nombres de marca con `translate="no"`. |

Se cumple: 3 tamaños con papel fijo, peso 400 en todo, `letter-spacing:-.02em` en L (en em), `balance` en L y `pretty` en M, «» y ¿? en español, el símbolo «×» real, `lang="es"` y las cifras de altura de mayúscula (por defecto de la fuente). Que H1 y H2 tengan el mismo tamaño es decisión del sistema (Daniel pidió 3 tamaños); no lo cuento como fallo.

## 2. Color y contraste (medido sobre el fondo real)

| Par | WCAG 2 | APCA Lc | Estado |
|---|---|---|---|
| Tinta #26211c / blanco #f3f3f0 | 14,35:1 | 95,6 | Bien |
| Pardo #6b6157 / blanco (S, pies y ayuda) | 5,44:1 | 73,0 | Pasa AA. APCA de texto no-cuerpo (60): bien |
| **Pardo en M como texto de lectura** (`.balda .dato`, 7 filas) | 5,44:1 | **73,0** | Pasa AA, pero **por debajo de Lc 75** de cuerpo (APCA, orientativo). #655b52 da Lc 75,5 (5,96:1) |
| Blanco / botón tinta | 14,35:1 | −97,5 | Bien |
| Blanco / botón :hover #3d352d | 10,82:1 | −93,0 | Pasa, pero **el hover baja el contraste** (L 0,252 → 0,335). Vercel pide que el estado activo suba el contraste |
| Blanco / botón :active #14110e | 16,92:1 | −99,3 | Bien. Solo cambia en ΔL 0,07: el pulsado casi no se nota |
| Tinta / balda:hover (chapa al 28 %) | 13,32:1 | 90,8 | Bien |
| Fondo de balda:hover / blanco | 1,08:1 | 0 | El fondo del hover es invisible. Lo único que se ve es el subrayado de `.que` y el paso del dato de pardo a tinta |
| Subrayado de enlace (tinta al 35 %) / blanco | 2,10:1 | 38,8 | En el pie, los enlaces y el texto normal son del mismo color y solo los separa este subrayado tenue. Al 55 %: 3,56:1 |
| Subrayado en `.razon` (pardo al 35 %) | 1,63:1 | 26,6 | Casi no se ve |
| Filete #d6d1c9 / blanco | 1,37:1 | 16,9 | Bien para un divisor (Lc 15) |
| ::selection, tinta / chapa | 10,93:1 | 78,8 | Bien |

Sin modo oscuro (es decisión, no fallo). Falta `<meta name="theme-color" content="#f3f3f0">`. En `forced-colors`, el `.boton` tiene `border:0` y se queda en texto suelto, sin contorno.

## 3. Estados: hover, foco y pulsado

- **Foco:** se ve en todas las paradas con Tab (2 px de tinta, separado 3 px, y −2 px dentro de la balda). Bien, y con 14:1. Pero la balda no subraya `.que` con el foco (solo con hover), así que el teclado recibe menos señal que el ratón.
- **Pulsado:** `.boton:active` solo cambia el fondo, con una transición de 200 ms, así que el pulsado llega tarde y casi no se ve (ΔL 0,07). No hay escala (Emil: `scale(.97)`, 100–160 ms).
- **Hover sin `@media (hover:hover)`:** medido en móvil táctil, después de un tap **la balda se queda con el fondo de chapa** (hover pegado). En `.balda`, `.boton:hover`, `a:hover` y `.boton.claro:hover`.
- **Tap:** no hay `-webkit-tap-highlight-color`, y en la captura del menú abierto el botón «Cerrar» se queda con el **recuadro azul por defecto de Chrome**, que no pertenece a esta paleta. Tampoco hay `touch-action: manipulation`.

## 4. Objetivos táctiles y menú móvil (390 px)

| Objetivo | Medido | WCAG 2.5.8 (24 px) | Recomendado (44) |
|---|---|---|---|
| «Pide precio» y «Menú» de la cabecera | 95,6×30,8 y 61,7×30,8 | Pasa | **Corto, 30,8** |
| «Pide precio» del cuerpo | 350×43,2 | Pasa | 0,8 px por debajo |
| «Escríbenos por WhatsApp» | 210,6×25,2 | Pasa | Corto |
| Enlaces del menú abierto | **~100×21**, con 28 px de paso | Pasa (por separación) | **Corto: es la navegación principal del móvil** |
| Enlaces del pie (11) | 350×19,6 con 3,4 px de hueco | **Falla por 0,4 px**: los círculos de 24 px con centros a 23,6 px se solapan (excepción de separación) | Corto |
| «Leer las reseñas en Google» y créditos | 21 de alto, en línea | Pasa (excepción de texto en línea) | — |

- **HIGH, a 320 px:** el texto de la marca acaba en x=172 y los botones empiezan en x=134,7: **37 px de solape, y «García» queda debajo de «Pide precio»** (captura `h320.png`). A 360 px solo quedan 2,7 px. Además, la caja del enlace `.marca` ocupa los 350 px de la fila, detrás de los botones, así que un toque en el hueco lleva a la portada. (WCAG 1.4.10 Reflow.)
- **Menú:** abre y cierra con `aria-expanded` (bien), pero **Escape no lo cierra** (medido: sigue en `true`) y **elegir «Contacto» no lo cierra** (medido). La etiqueta cambia de «Menú» a «Cerrar» y además lleva `aria-expanded`, así que el lector de pantalla anuncia el estado dos veces (menor). Los enlaces del menú van subrayados siempre y en el escritorio solo al pasar el ratón: es incoherente, pero se puede defender.
- No hay enlace para saltar al contenido. Hay 8 paradas de cabecera antes de `<main>`, aunque el landmark `main` ya existe (recomendación, no fallo).

## 5. Movimiento

- **El velo (`.velo`, opacidad de 0,4 a 0 en 2,4 s, `cubic-bezier(.16,1,.3,1)`):** medido con la foto servida 1,5 s tarde, a los 1250 ms el velo ya está en 0,01 y la foto llega a los 1500 ms. **En una red lenta, el único movimiento de la página no se ve nunca.** Además, con esa curva expo, el 80 % del cambio pasa en los primeros 500 ms, así que la «luz lenta» de 2,4 s se percibe como un fundido de unos 0,6 s. La animación es una keyframe disparada al pintar, no al decodificar la imagen.
- Reduced-motion: correcto (`animation: none`, opacidad final 0 y `scroll-behavior: auto`).
- Las transiciones de color con `ease` a 200 ms están bien para hover (Emil). La del pulsado debería ser más corta (ver §3). No hay `transition: all` (bien).

## 6. Imágenes y LCP

| Imagen | Fichero real | Se muestra | Bytes | Problema |
|---|---|---|---|---|
| `canto-movil-720.webp` (LCP en móvil) | **640×620** (el nombre dice 720 y no es cuadrada) | 390×390 a 3x → necesita 1170 px | 62 KB | **Ampliada 1,83× a 3x y 1,22× a 2x**: el LCP del móvil sale blando |
| `canto-2160.webp` (LCP en escritorio) | 2160×680 | 1440×364 a 2x → necesita 2880 | 264 KB | 0,75× de densidad a 1440@2x. Recodificada a q72: 223 KB (−15 %) |
| `mano-melamina-1920.webp` | 1920×1300 | **350×233 a 390** y 668×445 a 1440 | **326 KB, el fichero más pesado de la página** | Sin `srcset`/`sizes`, sin `loading="lazy"` y sin `decoding="async"`. Probado: a 1000 px y q72 pesa **37 KB (−289 KB, −89 %)**; a 1400 px, 78 KB |

- LCP = la imagen del canto en todos los anchos (medido). Le falta `fetchpriority="high"`.
- Peso total: **escritorio 640 KB** y **móvil 438 KB, de los que el 74 % es la foto de la mano, que está por debajo del pliegue**.
- Fuente: el `preload` y el `swap` están bien. CLS con la fuente servida 1,2 s tarde: 0,027 a 1440 y 0,004 a 390. Está por debajo de 0,1, pero lo medí con DejaVu Serif, no con Georgia (no está instalada aquí).
- Los `width`/`height` están puestos y la CLS de las imágenes es 0 (bien).

## 7. Retícula (medido a 1440 y 1024)

Los bordes izquierdos caen en 40, 386, 732 y 1078, que son las columnas 1, 4, 7 y 10, y el borde derecho del botón de la cabecera en 1400. A 1024 dan 40, 282, 524, 766 y 984. **Retícula exacta.** Hay dos excepciones a 768–960: los bloques de texto ocupan las columnas 1–10 (terminan en x≈609) mientras las baldas y el pie llegan a la 12 (x≈728), y `.balda .dato` empieza en la columna 6. Son dos bordes derechos distintos en la misma pantalla.

---

## Arreglos priorizados (uno por línea: zona — actual → propuesto)

1. `.cab` en ≤760 px — la marca y los botones comparten celda (37 px de solape a 320) → `grid-template-columns: minmax(0,1fr) auto; column-gap: 12px`, `.marca{grid-column:1; min-width:0}` y `.acciones{grid-column:2}`, para que la marca pase a dos líneas en lugar de quedar tapada.
2. `.entrada/.oficio/.cierre .texto` — `padding-top: .35em` (mayúsculas a 5,4 px y bases a 17 px) → `padding-top: calc(.155 * var(--l) - .315 * var(--m))` (≈1,8 px), que alinea la altura de mayúscula del texto M con la del titular L; y corregir `jerarquia.md`, que habla de línea base.
3. `mano-melamina-1920.webp` — un solo fichero de 1920 px y 326 KB, cargado sin lazy → `srcset` de 700w, 1000w y 1400w (q72: 20, 37 y 78 KB), `sizes="(max-width:760px) calc(100vw - 40px), (max-width:960px) 83vw, 46vw"`, `loading="lazy"` y `decoding="async"`.
4. `canto-movil-720.webp` — 640×620, ampliada 1,83× en el LCP del móvil → exportarla cuadrada a 1200×1200 (y 800×800) con `srcset="… 800w, … 1200w" sizes="100vw"`, y `fetchpriority="high"` en el `<img>` del canto.
5. `.velo` — keyframe al pintar y curva expo (se acaba antes de que llegue la foto) → `.js .velo{opacity:.4; transition: opacity 1.6s cubic-bezier(.45,0,.25,1)}` y `.js .marco.lit .velo{opacity:0}`, añadiendo `.lit` tras `img.decode()` (o enseguida si `img.complete`). Sin JS, sin velo, y reduced-motion igual que ahora.
6. `.dch p, .balda .dato, .gente .texto > p` — sin tope (95 caracteres a 1920 y 131 a 2560) → `max-width: 34em` (680 px ≈ 72 caracteres); `.razon` → `grid-column: 1 / 7` (151 → unos 70 caracteres).
7. Pie, texto — «M-30» partido y cifras sueltas → `<span class="nw">M-30</span>` con `.nw{white-space:nowrap}` (la fuente no tiene U+2011) y U+00A0 en «2440 × 1220», «29,99 €», «182 €», «10 mm», «15 mm», «Mendívil 24», «bus 141» y «915 510 262».
8. Menú móvil, `.menu-movil a` — 21 px de alto y 28 px de paso → `display:block; padding-block:12px` (filas de 44 px), con `row-gap:0` en `.menu-movil ul`.
9. Cabecera móvil, `.cab .acciones .boton` — 30,8 px de alto → `min-height: 44px`; en el cuerpo, `.boton` de 43,2 → `min-height: 44px`.
10. Enlaces del pie, `.pie section` — 19,6 px con 3,4 px de hueco (falla 2.5.8 por 0,4 px) → `row-gap: 8px` en el escritorio y, en ≤760, `.pie a{padding-block:12px}` con `row-gap:0`.
11. JS del menú — Escape y los enlaces internos no lo cierran → `keydown` Escape que cierra y devuelve el foco a `.menu-boton`, y cierre al pulsar cualquier `#menu-movil a`; dejar la etiqueta fija en «Menú» y que el estado lo dé `aria-expanded`.
12. Hover — sin control de dispositivo (hover pegado tras un tap) → envolver `.balda:hover`, `.boton:hover`, `.boton.claro:hover` y `a:hover` en `@media (hover:hover) and (pointer:fine)`.
13. `.boton:active` — solo el fondo, 200 ms (ΔL 0,07) → `transform: scale(.97)` con `transition: background-color .15s ease, transform .16s cubic-bezier(.23,1,.32,1)`.
14. `.boton:hover` — #3d352d, que baja el contraste → cambiar el fondo por un subrayado interior (`box-shadow: inset 0 -2px 0 var(--chapa)`) o dejar el hover en el mismo #26211c y la respuesta en el pulsado.
15. `.balda:focus-visible .que` — sin señal de texto → la misma regla que `.balda:hover .que` (`text-decoration-color: currentColor`).
16. Interlíneas — 19,6, 25,2, 56,16 y 36,72 px → `--s-al: calc(20/14)` (20 px), `--m-al` en móvil `calc(28/18)` (28 px; 1,56 es mejor para leer), `--l-al: calc(56/52)` y `--l-al` en móvil `calc(40/34)` (1,18), para que todo caiga en una rejilla de 4 px.
17. Unidades — `--l/--m/--s` en px → `3.25rem`, `1.25rem` y `.875rem` (móvil `2.125rem` y `1.125rem`); `@media (max-width:760px)` → `47.5em` (y 1180 → `73.75em`, 960 → `60em`).
18. `body{font-variant-numeric}` — `tabular-nums lining-nums` (no hace nada en esta fuente) → `proportional-nums` en el cuerpo, y la memoria corregida.
19. `.t-s` — sin `text-wrap` → `text-wrap: pretty` (quita «canto.», «empezar.» y «Vallecas)»).
20. `a` — subrayado de `currentColor` al 35 % (2,1:1 en tinta, 1,63:1 en pardo) → al 55 % (3,56:1).
21. `-webkit-tap-highlight-color` — azul por defecto → `transparent` en `a, button` y `touch-action: manipulation` en `html`.
22. `.balda .dato` en M (Lc 73, por debajo de 75 de cuerpo en APCA) → decisión de Daniel: el pardo a #655b52 (Lc 75,5 y 5,96:1), o dejarlo pasando AA.
23. `.boton` en forced-colors — `border:0` → `border: 1px solid transparent` (Windows lo pinta como ButtonBorder).
24. `blockquote p::before` — la comilla empuja 12 px → `text-indent: -.6em` en `.gente blockquote p` (comilla colgada) y `hanging-punctuation: first` como extra.
25. `.marca` y el H1 — sin protección ante traducción → `translate="no"`.
26. `<head>` — sin color de tema → `<meta name="theme-color" content="#f3f3f0">`.
27. Raíz — `-webkit-font-smoothing` en `body` → en `html`, junto con `-moz-osx-font-smoothing: grayscale`, y quitar `text-rendering: optimizeLegibility`.
28. Saltar al contenido — no hay → `<a class="salto" href="#main">Ir al contenido</a>` como primer enlace, con `id="main"` en `<main>`.
29. `.balda` — dos `<span>` seguidos sin espacio (Chromium lee «Corte y canteado Corte a…», pero otros motores pueden juntar «canteadoCorte») → un espacio literal entre `</span>` y `<span class="dato">`.
30. 768–960 — los bloques terminan en la columna 10 y las baldas en la 12 → que el texto también llegue a la 12 (`.izq, .dch{grid-column:1/-1}` con el `max-width` del punto 6), para tener un solo borde derecho.

## No verificado
- Georgia real como respaldo (la CLS se midió con DejaVu Serif) y el renderizado en Safari o iOS (`text-box`, `hanging-punctuation`).
- Zoom del navegador al 200 % en un navegador real: solo comprobé que la letra no escala con la `font-size` de la raíz.
- Lectores de pantalla reales (VoiceOver y NVDA): solo miré el árbol de accesibilidad de Chromium.
- Windows en alto contraste.
- LCP en una red real: todo se sirvió desde `file://`.

Capturas de trabajo (temporales): `/tmp/claude-0/-home-user-telegram-pantry-bot/4cb1a656-fbcb-52c7-b8ab-a23c9aae1301/scratchpad/det/` (`h320.png`, `menu390.png`, `focovp-7.png` y los JSON de medidas).
