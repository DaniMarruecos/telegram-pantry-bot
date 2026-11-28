# Dirección visual — «El taller de Mendívil»

Director de arte · 28-11-2026 · Una sola dirección, pensada para MEGA.
Va con `diseno/tokens.css` (las variables) y con los bocetos de portada y encimeras (rutas en §12).
Leído antes de decidir: `estado.md` (el 1/10), `investigacion/referencias-diseno.md` (sobre todo «Lo visto en
captura»), `estrategia/mapa-web.md`, `estrategia/recorridos.md`, `.agents/product-marketing.md`, las capturas de
referencias y de las dos webs actuales, las fotos de `assets_raw/` y las skills `frontend-design`, `impeccable`
(new-work, craft-floor, mode-persuade, critique-rubric), `design-taste-frontend`, `emil-design-eng`,
`make-interfaces-feel-better` y `web-design-guidelines`.
Los scripts de `impeccable` y de `design-taste-frontend` no están instalados (solo el texto): he aplicado sus
reglas a mano y la crítica final la he hecho yo sobre las capturas (§13).

**Leyenda:** `[confirmar]` = lo tiene que dar el negocio. `[foto pendiente]` = hueco que hay que fotografiar.

---

## 0. En seis líneas

1. **La idea:** la web es el taller de Mendívil. Arriba, el verde claro de la pared; abajo, el zócalo verde
   oscuro donde está el teléfono y la dirección. El rojo es el del lápiz de carpintero y solo apunta medidas.
2. **El color sale del negocio,** no de una paleta de moda: muestreado de su foto del taller y de su muestrario de
   compacto. Además conserva el verde que MEGA ya usa en su web y en su logo.
3. **La letra:** Hepta Slab para titulares, teléfono y precios (una slab robusta, de rótulo de comercio de barrio,
   sin condensar) y Atkinson Hyperlegible Next para leer (hecha para leerse bien a cualquier edad). Las dos libres.
4. **La portada abre con las dudas del mostrador** y el teléfono en grande con WhatsApp al lado (J. Muñoz y
   Maderas Pérez, lo que Daniel señaló como lo mejor). Nada de tarjetas iguales, etiquetas ni tablas.
5. **El momento propio:** en el formulario de encimera los campos de largo van encima del dibujo de la encimera,
   sobre las cotas, y la cota se traza en rojo cuando escribes la medida. Pedir precio parece apuntarlo con el
   carpintero, no rellenar un impreso.
6. **Las fotos ponen el resto del color** (deVOL): reales, sin filtros. Las que hay son pocas y pequeñas: la lista
   de fotos pendientes (§6.3) es parte de la entrega.

---

## 1. La idea y por qué sirve al negocio

MEGA es un almacén de barrio con taller, dos personas, desde 1989. El que llega quiere saber tres cosas: qué es
esto, si me sirve para lo mío y cómo pido precio (`mapa-web.md` §4.1). Lo que suspendió Daniel era lo contrario
de un taller con gente: frío, técnico, condensado, en cajas.

La dirección toma el sitio real como sistema, no como adorno:
- **Pared y zócalo.** En la foto del taller (`taller.jpg`) las paredes están pintadas en dos tonos de verde, claro
  arriba y oscuro abajo, como tantos talleres de Madrid. Cada página repite ese orden: empieza en la pared (verde
  claro, donde está el titular) y termina en el zócalo (verde oscuro, donde están el teléfono, el WhatsApp, la
  dirección y el horario). El cliente siempre acaba donde puede llamar.
- **El lápiz rojo.** Es el color con el que se apunta la medida en el tablero. En la web solo hace eso: cotas en
  los dibujos, la marca de «por confirmar» en la demo y los avisos de error. Nunca en botones ni fondos.
- **El mostrador.** La portada habla como el que atiende: preguntas reales y respuestas con números de verdad
  (precio del tablero, canto hasta 15 mm, corte gratis a escuadra).

Por qué funciona para vender: el teléfono y WhatsApp están en la primera pantalla y al final de cada página;
cada página de producto dice en una línea qué hace falta para dar precio; el formulario de encimera cabe en menos
de un minuto en el móvil (`recorridos.md` §9) porque el dibujo sustituye a las explicaciones.

**Lo que esta dirección rechaza:** la web «artesana» de IA (crema, serif fina de alto contraste y terracota); su
contrario industrial (negro, letra condensada, cajas y tablas, el 1/10); y la plantilla de tarjetas con icono.

---

## 2. Color

Estrategia: **comprometida** (un verde lleva el 30–50 % de cada página: la cabeza y el pie), con blanco de
lectura en medio y un rojo de acento muy escaso. Muestreado con Pillow sobre las fotos del negocio.

| Nombre | Hex | De dónde sale | Para qué |
|---|---|---|---|
| Pared | `#DCE9E0` | Pared del taller, verde claro (muestra `#7AAA97` bajo fluorescente, aclarada) | Cabeza de cada página, bloques tintados («Cómo te damos precio», preguntas) |
| Zócalo | `#1E3B30` | Zócalo del taller (muestra `#224232`) | Pie y contacto de cada página, botón principal |
| Blanco | `#FBFCFA` | Melamina blanca, el tablero que más venden | Fondo de lectura. Es blanco, no crema |
| Grafito | `#1A201E` | Mina de lápiz | Texto |
| Gris | `#4F5A55` | — | Texto secundario (7:1 sobre blanco) |
| Lápiz | `#B8322A` | Vigas rojas del taller y compacto «rojo» del muestrario (`#942C39`), avivado | Cotas, «por confirmar», errores. Nada más |
| Canto | `#C99E6B` | Cantos de madera (`corte.jpg`) | Solo en dibujos de tablero |

Contrastes comprobados: texto sobre pared 13:1; gris sobre pared 5,7:1; blanco sobre zócalo 11,8:1; lápiz sobre
blanco 5,8:1. WhatsApp conserva su verde solo en su icono pequeño: se reconoce por el icono.

Reglas:
- Una página lleva pared arriba y zócalo abajo. En medio, blanco; como mucho una banda de pared más.
- El rojo nunca rellena. Si aparece en más de tres sitios por pantalla, sobra.
- El color fuerte lo ponen las fotos y las muestras reales (los 16 compactos, las melaminas).

---

## 3. Tipografía

| | Hepta Slab | Atkinson Hyperlegible Next |
|---|---|---|
| Papel | Titulares, teléfono, precios, nombres de producto, preguntas | Todo el texto, menús, botones, formularios |
| Autor y licencia | Mike LaGattuta (Mjrsk), SIL OFL 1.1 | Braille Institute of America, 2025, SIL OFL 1.1 |
| Origen | fontsource, `hepta-slab` variable 100–900 | fontsource, `atkinson-hyperlegible-next` variable 200–800 |
| Peso del fichero (latin, woff2) | 70 KB | 34 KB |

**Por qué estas dos:** probé Recursive Casual (de rótulo pintado), Aleo y Hepta Slab junto a Atkinson con los
textos reales. Recursive resultaba de juguete en titular y de terminal informático en texto (justo el aire
técnico que suspendió). Hepta Slab es una slab de trazo uniforme: ancha, firme y cálida, con el aire de los
rótulos de ferretería y almacén de barrio, sin ser condensada ni fina de alto contraste. Sus números son lo mejor
que tiene, y aquí los números (915 510 262, 29,99 €, 2440 × 1220) son protagonistas. Atkinson se hizo para que se
lea bien con poca vista: buena para un público que va del carpintero de 60 años al vecino con el móvil en la mano.
Un detalle que se queda a propósito: su cero lleva un punto dentro. En una web de medidas distingue el 0 de la O.

Escala (en `tokens.css`): h1 40–76 px, h2 32–52, h3 24–34, texto 18, etiquetas 16, notas 14. El teléfono, 44–88
px. Titulares con `text-wrap: balance`, interlínea 1,04 y tracking -0,018 em. Texto a 64 caracteres por línea.

Reglas: sin mayúsculas sostenidas, sin etiquetas encima de los titulares, sin una palabra del titular en otro
color o en cursiva. Los titulares se alinean a la izquierda.

---

## 4. Composición

**Portada, primera pantalla (1440):** titular grande a la izquierda en tres líneas; debajo la entrada; debajo el
teléfono como rótulo (88 px) con «Escríbenos por WhatsApp» y «Pide precio» al lado; a la derecha, abajo, la
dirección y el horario. La foto del taller asoma al pie de la pantalla y cruza a la sección siguiente.
**Portada (390):** el mismo orden en una columna; el teléfono ocupa el ancho; los botones a lo ancho.

**Página de producto (encimeras):** pared con migas, titular, entrada, la línea «Para darte precio nos basta
con…» y dos botones; foto del material a la derecha. Después, por orden de `mapa-web.md` §4.3: materiales (una
fila por material, no tarjetas), usos (cada uno abre el formulario ya marcado), formulario, preguntas, zócalo.

**Ritmo:** pared → blanco → (banda de pared) → blanco → zócalo. Aire entre secciones de 56 a 120 px; más aire
encima de un titular que debajo. Rejilla de 12 columnas, contenido máximo de 1216 px, margen de 16 px en móvil.

Reglas que vienen de las skills y del 1/10:
- Nada de tarjetas iguales con icono. Las listas de producto son filas con filete fino: nombre, su dato más fuerte.
- Numeración solo si es secuencia real: los tres pasos de «Cómo te damos precio» sí; los materiales no.
- Nada de tablas para el cliente. Los precios del tablero se dibujan: cada grueso es un canto de 10, 16 o 19 px
  con su precio al lado.
- Un botón principal (verde zócalo, macizo) y uno secundario (contorno). Rectos, radio de 3 px, 48 px de alto.
- Radios por tamaño: 3 px en campos y botones, 6 px en fotos, 12 px en el panel del formulario y la banda del
  tablero. Sombras: solo la barra fija del móvil.

---

## 5. El elemento propio: la cota de lápiz

Una cota es la línea con dos topes y la medida en medio que dibuja el carpintero. Es el único adorno de la web y
siempre informa:
- **Portada:** el tablero de melamina dibujado con sus cotas 2440 y 1220, al lado de los tres precios.
- **Encimeras, formulario:** el plano de la encimera (recta, en L, en U o con isla) con la pared rayada. Los campos
  «Tramo 1», «Tramo 2»… están sobre su cota. Al escribir, la cota se traza en rojo (520 ms, ease-out) y se queda
  roja cuando tiene medida. Es el único movimiento que no responde a un toque directo, y responde a tu medida.
- **Después (F2):** la guía de medida del cubrerradiador (ancho +5, alto +3, fondo +5) y el despiece de corte.

Dónde no va: de fondo, de separador, en fotos o como marco decorativo.

---

## 6. Fotos

### 6.1 Tratamiento
- Reales, sin filtros, sin duotonos, sin viñetas. La foto verdadera gana a la bonita (`referencias-diseno.md` §6.5).
- Esquinas de 6 px y un filete interior de 1 px negro al 10 % (para que el blanco de la foto no se funda).
- Sin pie que explique la foto; el texto alternativo describe la escena y nombra la máquina o el material.
- Nunca ampliar una foto más de 1,5 veces. Si no llega, se usa más pequeña o se marca como hueco.
- Retratos en vertical 4:5; taller y trabajos en horizontal 3:2; materiales en cuadrado.

### 6.2 Lo que hay en `assets_raw/` y qué hago con cada foto

| Foto | Tamaño | Veredicto |
|---|---|---|
| `taller.jpg` | 800 × 242 | La mejor: el taller real, con la Holz-Her Sprint 1417, las vigas rojas y las paredes verdes. Portada. Pequeña: a 1440 se amplía 1,5 veces y se nota. Hace falta en alta (§6.3) |
| `corte.jpg` | 1082 × 1080 | Cantos de tableros apilados. Cabeza de encimeras y «Lo montas tú». `[confirmar que es suya y no de un proveedor]` |
| `abuhardillado.jpg` / `bajoescalera.jpg` | 1024 × 576 | Son el mismo fichero. Armario bajo escalera, trabajo real. Lleva marca de agua «megasl.com»: pedir el original |
| `exposicion.jpg` | 444 × 402 | La exposición. Real pero pequeña: solo en miniatura |
| `detalle.jpg`, `libreria.jpg`, `escalera.jpg`, `interior.jpg` | 1024 × 576 y 431 × 768 | Trabajos reales con marca de agua. Útiles para `/trabajos/` con el original |
| `canteado.jpg` | 440 × 247 | Demasiado pequeña: fuera |
| `frente.jpg` | 1078 × 1079 | Parece un render de catálogo: fuera hasta saber si es suya `[confirmar]` |
| `sw00`–`sw15` | 512 × 385 | Los 16 colores del compacto Abet de su web. Recortados como muestras pequeñas en encimeras |
| Logo actual (sierra y letras verde-amarillo) | 200 × 103 | No se usa en los bocetos: el nombre va compuesto en Hepta Slab. Si quieren conservar el logo, se redibuja limpio `[confirmar con el negocio]` |

### 6.3 Fotos pendientes (por orden de impacto)

| # | Qué | Dónde va |
|---|---|---|
| 1 | Las dos personas (Santiago y Eugenio `[confirmar]`): una en el mostrador, de frente; otra trabajando en la canteadora | Portada «Somos dos», quiénes somos |
| 2 | La fachada de Calle Mendívil 24 con el rótulo, de día, desde la acera de enfrente | Contacto, zócalo, quiénes somos |
| 3 | El taller en horizontal, la misma vista que `taller.jpg`, a 2400 px o más | Portada |
| 4 | Manos cortando en la máquina mural y la canteadora pegando canto, de cerca | Corte de tablero |
| 5 | Encimeras hechas por MEGA en su sitio: una de cocina, una encima de la lavadora, una de baño | Encimeras (cabeza y usos) |
| 6 | Canto de una encimera de roble alistonado y canto de compacto, de cerca, con luz de ventana | Encimeras, materiales |
| 7 | El muestrario real de compacto y de melamina en la exposición | Encimeras, corte, catálogo |
| 8 | Un boceto a mano de un cliente con sus medidas (con permiso) | Portada «Cómo te damos precio» |
| 9 | Una foto antigua del almacén, de 1989–1990, para ponerla junto a una de hoy | Quiénes somos |
| 10 | Los originales sin marca de agua de los trabajos ya publicados | Trabajos hechos |

Para hacerlas: un móvil reciente basta. Luz de día o la del taller, sin flash. Gente trabajando, no posando. Nada
de atrezo: la garrafa de agua y los listones apoyados también cuentan (J. Muñoz).

---

## 7. Iconos

Lucide (licencia ISC), trazo de 1,75 px, en `currentColor`; el de WhatsApp, de Simple Icons (CC0). Solo los que
hacen falta: teléfono, WhatsApp, cámara, sitio, horario, salida a otra web, aviso, menú, confirmado. Nunca
emojis ni iconos de relleno encima de tarjetas.

## 8. Movimiento

Poco y con sentido (emil-design-eng, make-interfaces-feel-better):
- Botones: cambio de color en 140 ms y `scale(0.97)` al pulsar.
- Enlaces: el subrayado se engorda y se vuelve rojo lápiz al pasar el ratón.
- Preguntas: la flecha gira al abrir (220 ms).
- La cota del formulario se traza al escribir (§5). Es el único momento.
- La barra fija del móvil se aparta cuando el formulario está a la vista.
- Sin animaciones de entrada por sección, sin parallax. Con «reducir movimiento», todo quieto.

## 9. Formularios y estados

Se escriben como una conversación con el del mostrador (`recorridos.md` §1):
- Preguntas en Hepta Slab («¿Para dónde es?», «¿De qué material?»), consejo de oficio debajo en gris.
- Opciones como fichas rectangulares de 48 px (no desplegables, no píldoras). Elegida: borde verde zócalo, fondo
  pared y una marca ✓ dibujada.
- Campos de 48 px, borde gris verdoso; al enfocar, borde zócalo y halo suave. Medidas con teclado numérico y «cm»
  dentro del campo.
- **Error:** en el sitio, en positivo, en rojo lápiz con icono: «Pon el largo del primer tramo o añade una foto, y
  te lo calculamos». El campo se tiñe de rojo muy claro y recibe el foco. Nunca un rojo arriba del todo.
- **Enviar:** «Enviar por WhatsApp» (principal) y «Enviar por la web»; «Copia el texto» por si WhatsApp no abre;
  una línea de privacidad.
- Lo que falta por diseñar en el front: «Enviando…», «Recibido» con la referencia ENC-…, adjunto añadido (miniatura
  con quitar), y el formulario de corte con subida de archivo.

## 10. Marcas de la demo

- **Dato por confirmar:** subrayado discontinuo en rojo lápiz y una etiqueta pequeña «por confirmar». Se ve, pero
  no grita. En producción, si el dato no llega, el bloque se quita.
- **Hueco de foto:** marco discontinuo sobre verde pared con rayado fino, icono de cámara y el texto «Foto
  pendiente: qué y dónde».

## 11. Variables

Todo está en `diseno/tokens.css`: colores con su origen, las dos fuentes con su `@font-face`, escala de texto,
espacios (base 4 px), tres radios, una sombra, curvas y tiempos de movimiento, y el alto mínimo de toque (48 px).
En Astro, las fuentes van en `public/fonts/` con los nombres del fichero y se precargan las dos.

---

## 12. Bocetos y capturas

HTML estático, con texto real (de `recorridos.md`, `mapa-web.md` y `negocio.md`; el redactor afinará los textos):
- Portada: `scratchpad/oficina/director-arte/boceto/index.html`
- Encimeras: `scratchpad/oficina/director-arte/boceto/encimeras.html` (el formulario funciona: cambia de forma,
  traza las cotas, valida y abre WhatsApp con el pedido escrito)
- Fuentes e imágenes autoalojadas en `boceto/fonts/` y `boceto/img/`. `boceto/build.py` monta las páginas desde
  `src-*.html` y `partes/` (cabecera y zócalo comunes).

Capturas (deviceScaleFactor 1) en `scratchpad/oficina/director-arte/capturas/`:
- `index-1440.png`, `index-390.png` (página entera) e `index-1440-pantalla1.png`, `index-390-pantalla1.png`
- `encimeras-1440.png`, `encimeras-390.png` y sus `-pantalla1.png` (la de 390 enseña la barra fija)
- Estados del formulario: `encimeras-390-estado-formulario-L.png`, `encimeras-1440-estado-formulario-L.png`
  (tramo 1 escrito y tramo 2 escribiéndose: cotas en rojo), `encimeras-*-estado-forma-U.png`,
  `encimeras-*-estado-error.png`

## 13. Autocrítica (impeccable: craft-floor, mode-persuade y rúbrica)

Lo que he corregido tras mirar las capturas: menú y botón partidos en dos líneas a 1440; titular demasiado
estrecho; las dudas del mostrador apretadas en dos subcolumnas (ahora tres columnas con el tablero como banda);
flechas de «sale de la web» en enlaces internos; desbordamiento lateral a 390; campos de medida que tapaban la
pared del dibujo y con «cm» encima del número; titular de encimeras en cinco líneas; fichas de forma partidas en
el móvil; la palabra «pared» ilegible a 390; el subtítulo de la marca apretado en la cabecera móvil.

Pasa: en una pantalla se sabe qué es, dónde está y cómo pedir (teléfono, WhatsApp y «Pide precio» visibles a
390 y 1440); contraste AA en todo el texto; toques de 48 px; foco visible; sin desbordamiento lateral a 390 ni
1440; sin etiquetas en mayúsculas, sin numeración falsa, sin tarjetas con icono, sin puntos medios, sin «→», sin
palabras prohibidas (revisado con grep en el HTML).

Riesgos honestos:
1. **Las fotos.** Con las que hay, la web se apoya mucho en tipografía y verde. Con las fotos de §6.3 sube un
   escalón; sin ellas, los huecos de «Somos dos» pesan.
2. **El verde oscuro con slab** puede leerse «institucional» si se abusa del zócalo. Por eso el zócalo es solo el
   pie y el botón; el resto es blanco y foto.
3. **La foto del taller a 1440** se ve blanda (800 px ampliados 1,5 veces). Es la primera foto a repetir.
4. **El cero con punto** de Atkinson es una rareza visible en precios y teléfonos del texto corrido; los grandes
   van en Hepta Slab, que no lo tiene.

No he podido: pasar los comprobadores automáticos de las skills (no están instalados) ni probar en un iPhone real.

## 14. Queda `[confirmar]` (para el jefe y el negocio)

Logo (conservar la sierra o quedarse con el nombre compuesto); nombres y permiso de Santiago y Eugenio; permiso
para la reseña de Google; si `corte.jpg` y `frente.jpg` son fotos suyas; originales sin marca de agua; materiales y
grosores de encimera, si hacen huecos y si instalan; horario único y cita previa; WhatsApp 660 079 491; vigencia de
los precios de melamina y puertas; colores de compacto en stock.

---

### Por qué esta dirección y no otra

Partí de siete cosas que el cliente de MEGA conoce de memoria: la pared en dos verdes del taller, el lápiz rojo
y las cotas en el tablero, el muestrario de colores del mostrador, el rótulo pintado del comercio de barrio, el
albarán de pedido, el canto del tablero cortado y la placa de calle de Madrid. El albarán llevaba otra vez al
«aspecto de formulario»; la placa de calle es de postal; el rótulo pintado a mano (Recursive Casual) salía
infantil. Las otras cuatro se sostienen juntas sin disfrazar la web: la pared da la estructura, el lápiz da el
único adorno, el muestrario y el canto dejan que el material ponga el color. Por eso es una sola dirección.
