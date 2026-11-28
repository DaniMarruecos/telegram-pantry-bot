⚠️ DEGRADED: single-context (delegated read-only run: crítico en frío lanzado por el jefe, sin subagentes, sin detector ni navegador por instrucción «no ejecutes scripts»)

# Panel ronda 2 · Impeccable · Portada A2 «El material» (28-11-2026)

Crítico en frío: no he diseñado esto ni he leído los paneles de la ronda 1. Sí he leído `decision-r1.md` (lo que se
pidió al diseñador) para no marcar como fallo algo decidido a propósito. Miré las cuatro capturas y el menú abierto antes
de leer `jerarquia.md` y `nota.md`. Calibración: `diseno/gusto-daniel.md` y `estrategia/portada-jerarquia.md`.
Referencias: Huguet, Nakagawa, Cumella y Union Boulangerie a 1440.

## Notas

| | Nota | Listón del jefe |
|---|---|---|
| Rúbrica Impeccable (10 heurísticas de Nielsen) | **30/40** (Good, 28–35) | ≥ 34 → **no llega** |
| Listón frente a las referencias del cliente | **6/10** | ≥ 8,5 → **no llega** |
| Carga cognitiva | 2 fallos de 8 (moderada) | — |
| Severidad | 0 P0 · 5 P1 · 5 P2 · 4 P3 | — |

**En una frase:** está bien hecha, es limpia y sirve a la jerarquía casi punto por punto, pero es la portada correcta de
2025 (hueco blanco cálido, serif de libro, filetes finos y un botón negro), no la de 2026 que pide Daniel. Le falta una
decisión con compromiso, y donde más se nota es en el material, que es justo lo que gusta de las cuatro referencias.

---

## Veredicto de especificidad (lo primero)

**¿Está hecha para MEGA o le serviría a cualquiera?** El contenido sí es de MEGA: 2440 × 1220, 29,99 €, 23 modelos,
«Lo montas tú / Te lo hacemos», «La gente de Mendívil». **El diseño, no.** Cambia las dos fotos y los textos y la misma
maqueta vale para un estudio de cerámica, una panadería de barrio o un despacho de arquitectura. La estructura es la del
molde: una entrada partida (titular a la izquierda, frase y botón a la derecha), una banda de foto a todo el ancho, una
lista con filetes, una franja de texto, foto con cita, cierre y pie de cuatro columnas. Ningún elemento visual sale del
negocio. El canto del tablero, que era la tesis de la dirección A, ha quedado en una foto de banco de imágenes.

**Escáner automático:** no se ejecutó (orden del jefe). Esto no significa «limpio»: el detector tampoco juzga la composición.
Lo he revisado a mano contra `craft-floor.md` (tabla más abajo).

---

## Rúbrica: 10 heurísticas, criterio a criterio

| # | Heurística | Nota | Evidencia |
|---|---|---|---|
| 1 | Visibilidad del estado | 3 | La balda reacciona al pasar y al enfocar (flecha +4 px, dato a tinta), el botón se encoge a 0,97 y el aviso de maqueta dice adónde llevará cada enlace. Pero el botón «Menú» no cambia de texto al abrirse: el estado solo lo lleva `aria-expanded`, y quien ve la pantalla no sabe cómo se cierra (`index.html` l. 420). |
| 2 | Lenguaje del usuario | 3 | Muy natural: «Lo montas tú», «Te lo hacemos», «Llámanos antes de venir», «Una foto, un boceto o unas medidas apuntadas». Fallan «canteado» en la primera frase sin explicar (el particular que compara no sabe qué es) y el origen de la reseña, que repite «ficha Armarios Madrid Online» dos veces seguidas y obliga a entender que hay dos fichas. |
| 3 | Control y salida | 3 | Enlace para saltar al contenido, Escape cierra el menú, el menú se cierra al elegir un enlace y el logo lleva a la portada. Nada atrapa. Sin 4 porque el menú del móvil empuja la página hacia abajo en vez de taparla, y para cerrarlo hay que volver arriba. |
| 4 | Coherencia | 3 | Sistema muy disciplinado: 3 tamaños, 1 peso, 1 familia, flecha → en escritorio, chevron › en el móvil y ↗ para lo externo. Se rompe en dos sitios: la reseña empieza en la columna 8 cuando todo lo demás que va a la derecha (frase de entrada, datos de la estantería, 3.ª columna del pie) empieza en la 7, y la misma acción «Pide precio» sale con dos aspectos en la misma vista (contorno arriba y relleno en la entrada). |
| 5 | Prevención de errores | 3 | Lo externo va marcado con ↗ y con texto para lectores de pantalla («se abre nuestra web de armarios»), y «Llámanos antes de venir» evita un viaje en balde. Pero el `aria-label` de WhatsApp promete «se abre la aplicación» y en escritorio se abre la web (l. 301 y 374). |
| 6 | Reconocer antes que recordar | 4 | Es lo mejor de la página. Menú visible en escritorio, la palabra «Menú» en el móvil y una estantería con las 7 líneas, cada una con su dato real. Nadie tiene que adivinar qué vende MEGA (Baymard F6). |
| 7 | Flexibilidad | 3 | Varias rutas sin estorbarse: botón, WhatsApp, enlace directo para profesionales (con «Soy profesional» ya marcado) y teléfono en el menú y en el pie. Sin 4 porque el profesional no tiene una ruta directa para subir el archivo. |
| 8 | Estética y minimalismo | 3 | Limpia y tranquila, sin adornos. Hay ruido de repetición: en la primera pantalla del móvil salen dos veces el nombre y dos veces «Pide precio» en 600 px. «Pide precio» aparece 4 veces en la página. En la estantería el nombre y el dato pesan casi igual (mismo tamaño y peso; solo cambia el color), y en escritorio hay un hueco muerto de unos 650 px entre «Tablero» y su dato. |
| 9 | Recuperarse de errores | 2 | En una portada apenas aplica, pero lo poco que puede fallar no está resuelto: WhatsApp en escritorio sin la app y las fotos sin color de reserva en «La gente» (el canto sí tiene `#b49a7c`). Nada está pensado para el fallo. |
| 10 | Ayuda | 3 | Hay ayuda justo donde hace falta: «Llámanos antes de venir», «Te damos el plazo con el precio» y «Una foto, un boceto…». Pero esa última frase solo sale en el cierre y no junto al primer botón, que es donde la jerarquía la ponía (bloque 1) y donde la persona decide. |
| | **Total** | **30/40** | **Good.** Base sólida, pero no llega al 34. |

## Carga cognitiva (8 puntos)

- ✅ Un solo foco · ✅ Agrupación en bloques (3 y 4 baldas) · ✅ Grupos visuales · ✅ Una cosa cada vez · ✅ Memoria de
  trabajo · ✅ Mostrar lo complejo solo cuando hace falta
- ❌ **Jerarquía visual:** «¿Eres carpintero o montador?» en L (52 px) es lo más llamativo bajo la primera pantalla, y la
  estantería, que la jerarquía pone como el bloque que más necesita quien no conoce el almacén, va toda en M. Pesa más el
  público secundario que el catálogo.
- ❌ **Pocas opciones:** la cabecera de escritorio da 7 opciones a la vez (6 enlaces y el botón). El menú visible está
  justificado por F8, así que es un fallo leve.

**2 fallos: carga moderada.**

## Recorrido emocional

El principio es bueno: el nombre, qué hacen y dónde, y una luz que entra en la foto. El punto bajo está en la estantería:
siete filas de texto del mismo peso, sin una sola imagen de material, justo cuando el visitante decide si MEGA tiene «lo
suyo». La cima es la foto del taller con la reseña. El final es correcto, aunque es un pie largo de enlaces subrayados.
En el móvil son casi dos pantallas.

---

## Lo que funciona

1. **Sirve a la jerarquía sin hacer trampas.** No hay teléfono ni dirección arriba, el menú está a la vista, solo hay una
   acción fuerte por pantalla, son 5 bloques y la estantería asoma a 1440 × 900 y a 390 × 844 (se ve en
   `pantalla1-1440.png` y `pantalla1-390.png`). Es lo que pidió el arquitecto.
2. **Sistema tipográfico real, no de adorno.** Tres tamaños con su papel (14/20, 20/28 y 52/56), interlíneas en una
   rejilla de 4 px, medida de 34 em, la frase de entrada alineada por la altura de mayúscula con el titular y `text-wrap:
   balance`. Es la calma de Cumella y responde a «no tiene sentido cada cosa de un tamaño».
3. **Superficies del navegador cuidadas.** Selección en color chapa, barra de desplazamiento con los colores de la
   paleta, anillo de foco de 2 px en tinta, subrayados con separación, objetivos de 44 px y el velo que espera a
   `img.decode()`. Así se nota que la página está construida y no montada con piezas.

---

## Problemas prioritarios

**[P1] 1. La primera pantalla es el molde, no una decisión.**
- *Por qué importa:* Daniel ya suspendió «lo típico» («esto me valdría hace un año, ahora no»). Titular a la izquierda,
  frase y botón a la derecha y foto en banda debajo es la entrada más repetida de la web actual. La foto, recortada a
  ~3:1 (1400 × 454, y más fina aún a 1920 por el `clamp`), se lee como un banner y no como «el material como portada»
  (Huguet) ni como «luz lenta sobre el material» (Nakagawa).
- *Arreglo:* elegir un gesto y comprometerse. Por ejemplo, que el nombre sea la marca: en la portada, el H1 sube al hueco
  del logo de la cabecera y desaparece el duplicado de 14 px. O que la foto mande y el texto se apoye en ella. Sin añadir
  piezas.
- *Comando:* `/impeccable bolder` (de composición, no de adorno) y después `/impeccable layout`.

**[P1] 2. La estantería pesa menos de lo que vale.**
- *Por qué importa:* es el bloque 2 de la jerarquía y debe leerse por capas, por los titulares (F9). Hoy el nombre de la
  balda y su dato tienen el mismo tamaño y el mismo peso; solo los separa el color, de tinta a pardo. En escritorio el
  nombre ocupa las columnas 1–6 con una o dos palabras, y queda un hueco de ~650 px que convierte la lista en una tabla
  de dos columnas. Es el «cajas y tablas» del primer suspenso.
- *Arreglo:* nombres en Wittgenstein 500 (la variable 400–900 ya se carga y se usa solo a 400). Siguen siendo 3 tamaños.
  Además, llenar el hueco con una muestra pequeña del material real de cada línea, en proporción 2:1 (la del tablero
  2440 × 1220), o mover el nombre a 1–4 y el dato a 5–11.
- *Comando:* `/impeccable typeset`, `/impeccable layout`.

**[P1] 3. El bloque de profesionales le roba la jerarquía al catálogo.**
- *Por qué importa:* «¿Eres carpintero o montador?» va en L, como el nombre de la empresa, y en una sola línea larga
  pesa más que el propio H1, que va partido en dos. Para un público secundario es demasiado ruido. Hoy hay tres
  titulares L en la página y ninguno manda.
- *Arreglo:* bajarlo a M con filete de tinta, como «La gente de Mendívil». L queda solo para el nombre y el cierre.
- *Comando:* `/impeccable typeset`.

**[P1] 4. Las dos fotos no parecen del mismo sitio ni del mismo carrete.**
- *Por qué importa:* las fotos se cambiarán, pero el tratamiento es una decisión de sistema que se queda. El canto es
  dorado y brillante. El taller es rojizo, con la herramienta en rojo saturado, desenfoque de fondo de banco de imágenes y
  una pose de «concentrado». Cumella y Union funcionan porque todo parece del mismo rollo documental. Además, el canto
  trae a la derecha unos tableros inclinados que, en la banda 3:1, ensucian el encuadre.
- *Arreglo:* una sola gradación para todas las fotos (misma temperatura, contraste bajo, negros algo levantados y grano
  fino) escrita en `sistema.html`. Para el canto, un encuadre horizontal puro: la pila vista de canto de lado a lado.
- *Comando:* `/impeccable polish`.

**[P1] 5. Primera pantalla del móvil con duplicados.**
- *Por qué importa:* en 600 px salen «Maderas Eugenio García» dos veces (14 px y 34 px) y «Pide precio» dos veces
  (contorno y relleno). La cabecera de la portada no se queda fija, así que su botón **solo se ve a la vez que el
  botón relleno**: en la portada no aporta nada.
- *Arreglo:* proponer al arquitecto que la cabecera de la portada no lleve «Pide precio». En las páginas de producto se
  queda, porque allí la cabecera acompaña. Sumado al punto 1 (el H1 como marca), el nombre sale una sola vez.
- *Comando:* `/impeccable distill`.

---

## Personas

**Jordan (particular que compara almacenes, primera vez):** lee «cortado y canteado» y no sabe qué es canteado.
«Corte recto gratis si son pocas piezas» le deja la duda de cuántas son «pocas». Pulsa «Pide precio» sin haber leído
que una foto o un boceto valen: esa frase está al final de la página.

**Casey (móvil, con una mano):** el botón relleno queda a media pantalla, al alcance del pulgar. Bien. Para llamar
necesita dos toques (Menú → número), y está bien según la estrategia. El pie son 17 enlaces en fila, cada uno de 44 px:
casi dos pantallas de subrayados.

**Riley (escéptico):** la única prueba social de la portada de MEGA es una reseña de **otra marca** («ficha Armarios
Madrid Online») y además habla de armarios, no de tablero. Los precios (29,99 € y 182 €) no tienen fecha ni marca de
«por confirmar». El botón «Menú» no dice «Cerrar».

**Profesional (carpintero o montador, segmento A):** encuentra su bloque enseguida, y el texto responde a su pregunta
(Excel, CSV, PDF, maciza hasta 15 mm, plazo con precio). «Mándanos tu despiece» le lleva a una página, no a subir el
archivo. Es aceptable, pero es un paso más.

**Viene de la ficha de Google:** encuentra lo que la ficha no dice (qué hacen y qué cuesta). Bien resuelto.

---

## Craft floor, punto por punto

| Comprobación | Estado | Evidencia |
|---|---|---|
| Contraste | ✅ | Tinta 14,4:1. Pardo `#655b52` sobre `#f3f3f0` ≈ 5,9:1 (calculado). El aviso sobre la foto va en blanco sobre tinta al 74 %. |
| Profundidad | ✅ | Sin sombras. |
| Espaciado | ✅ con reparo | Más aire encima de cada rótulo que debajo. Pero los 128 px por arriba y por abajo dejan «Profesionales» flotando sin ancla, con media pantalla vacía a la derecha. |
| Tipo | ⚠️ | Medida, tamaño máximo, interlínea y `balance`, bien. Los saltos de tamaño se ven, pero **no hay salto de peso**: todo va a 400 y por eso el nivel medio queda plano. |
| Movimiento | ✅ | Un momento con autor (el velo de 1,6 s tras `decode()`), respeta `prefers-reduced-motion` y sin JS no hay velo. Como «luz» es tímido: dura 1,6 s, va sobre una banda y no se nota la luz. |
| Estados | ⚠️ | Pasar el ratón, foco y pulsar, bien. «Menú» no cambia de texto. Las fotos de «La gente» no tienen color de reserva. |
| Superficies del navegador | ✅ | Selección, barra de desplazamiento, foco y separación del subrayado, todo con la paleta. |
| Textos | ⚠️ | La voz es la del negocio. El origen de la reseña es torpe y repetitivo. |
| Todo lo de la jerarquía | ⚠️ | Falta «Una foto o un boceto…» junto al primer botón (la ronda 1 pidió que saliera una sola vez y el diseñador la dejó en el cierre; la jerarquía la quería en el bloque 1). |
| **Rechazar:** barra en un lado de una caja redondeada | ❌ | `.boton:hover { box-shadow: inset 0 -3px 0 var(--chapa) }` sobre `border-radius: 2px` (l. 110): es justo el gesto que `craft-floor.md` manda reescribir. |
| Rechazar: antetítulos, tarjetas, cifras gigantes, números de sección, degradados, emojis como iconos, letra del sistema | ✅ | No hay ninguno. Los rótulos de grupo son H2 con información (dos caminos), no antetítulos. Los iconos son SVG y la letra está autoalojada. |

## ¿Sirve a la jerarquía aprobada?

| Bloque | ¿Lo sirve? | Nota |
|---|---|---|
| Cabecera | Sí | Menú visible en escritorio y «Pide precio» + «Menú» en el móvil, como se pidió. El botón de la cabecera sobra en la portada (P1-5, a proponer). |
| 1 · Primera pantalla | Casi | H1, frase, botón, WhatsApp y foto a sangre que deja asomar la estantería ✅. Falta la frase de tranquilidad bajo el botón. |
| 2 · Estantería | En contenido sí, en peso no | Las 7 baldas, cada una con su dato y entera como enlace ✅. Visualmente es el bloque más débil (P1-2, P1-3). |
| 3 · Profesionales | Sí, con demasiado volumen | Franja sin tarjeta ✅. El titular en L pesa más de la cuenta. |
| 4 · La gente | Sí | Foto, una reseña, nota y enlace ✅. La reseña está fuera del eje de la columna 7. |
| 5 · Cierre | Sí | ✅ |
| Pie | Sí | Los datos de contacto están aquí ✅. En el móvil es demasiado largo. |

---

## Listón frente a las referencias del cliente: 6/10

| Referencia | Qué le gusta a Daniel | Qué tiene A2 | Distancia |
|---|---|---|---|
| **Huguet** | El material es la portada, con una retícula fina y visible | Hay retícula de 12 columnas y filetes, pero el material es una banda bajo el texto y la estantería no tiene ninguna imagen de material | Grande |
| **Nakagawa** | Luz lenta sobre el material a pantalla completa y calma | La idea del velo es buena, pero va sobre una banda de 3:1 y dura 1,6 s: no se percibe como luz | Media |
| **Cumella** | Sobriedad tipográfica y fotos de carrete | La tipografía está a su nivel (es lo mejor de A2). Las fotos son de banco de imágenes, brillantes y sin gradar, lo contrario del carrete | Media |
| **Union Boulangerie** | Manos trabajando y barrio | En la primera pantalla no hay manos ni trabajo en marcha. «La gente de Mendívil» es el único guiño de barrio | Grande |

**6/10:** iguala a las referencias en calma y en tipografía, y se queda lejos en lo que las hace memorables, que es el
material y el trabajo a la vista con un gesto comprometido. Para llegar a 8,5 no hace falta añadir nada. Hay que decidir.

---

## Arreglos priorizados (uno por línea)

1. **[P1]** Estantería: los nombres de balda en Wittgenstein 500 y el dato en 400 pardo, al mismo tamaño M; sigue habiendo 3 tamaños y se lee por titulares.
2. **[P1]** «¿Eres carpintero o montador?» baja de L a M con filete de tinta, como «La gente de Mendívil»; L queda solo para el nombre y el cierre.
3. **[P1]** Portada: el H1 «Maderas Eugenio García» pasa a ser la marca arriba a la izquierda y se quita el nombre de 14 px de la cabecera solo en la portada; el nombre sale una vez.
4. **[P1]** Estantería en escritorio: llenar el hueco de las columnas 4–6 con una muestra pequeña del material real de cada línea en proporción 2:1 (la del tablero) o, si no, nombre en 1–4 y dato en 5–11.
5. **[P1]** Una sola gradación para todas las fotos (temperatura común, contraste bajo, negros levantados y grano fino), escrita en `sistema.html`, para que parezcan del mismo carrete, como en Cumella.
6. **[P1]** Canto: encuadre horizontal puro (pila de tableros vista de canto de lado a lado, sin los tableros inclinados de la derecha) para que la banda no parezca un recorte.
7. **[P2]** Proponer al arquitecto que la cabecera de la portada no lleve «Pide precio»: no es fija y su botón solo se ve a la vez que el relleno.
8. **[P2]** «Una foto o un boceto a mano nos valen para empezar» va bajo el primer botón, en S pardo (bloque 1 de la jerarquía), y sale del cierre si solo puede aparecer una vez.
9. **[P2]** La reseña pasa a las columnas 7–12 y la foto a la 1–6, para recuperar el eje de la columna 7 que llevan la frase de entrada y los datos.
10. **[P2]** El origen de la reseña en una línea: «Reseña de Google, mayo de 2026 · ficha Armarios Madrid Online: 4,3 de 5, 54 reseñas», con el enlace «Ver las reseñas ↗».
11. **[P2]** Pie del móvil: «Lo que hacemos» y «Legal» en dos columnas, para bajar de 17 enlaces en fila a unos 10.
12. **[P3]** Al pasar el ratón por el botón, el fondo cambia a un tono algo más claro que la tinta en lugar de la raya interior de abajo (`inset 0 -3px`), que `craft-floor.md` rechaza.
13. **[P3]** El botón «Menú» dice «Cerrar» con el menú abierto.
14. **[P3]** `aria-label` de WhatsApp sin «(se abre la aplicación)», porque en escritorio se abre la web.

## Observaciones menores

- A 1920 la banda del canto se queda en 560 px de alto por ~1900 de ancho (3,4:1). Cuanto mayor es la pantalla, más
  banner parece.
- El aviso «Foto de muestra» va en una pastilla oscura con esquinas redondeadas encima del motivo. En «La gente» va como
  pie de foto en S pardo, que es más limpio. Conviene usar el mismo en las dos.
- La foto de «La gente» no tiene color de fondo de reserva mientras carga; el canto sí.
- Los precios salen como hechos sin marca visible de «por confirmar» (`nota.md` §9 sí lo dice). Antes de enseñarlo al
  negocio, mejor que lo sepa Daniel.
- `scroll-behavior: smooth` en toda la página hace que el ancla `#contacto` baje muy despacio en una portada larga.
  Es aceptable.

## Preguntas para el diseñador

- Si la portada solo pudiera tener **una** imagen, ¿sería una banda de 3:1 o el material ocupando de verdad la pantalla?
- ¿Qué tendría esta página que no pudiera tener una panadería con el mismo sistema?
- ¿Y si la proporción 2:1 del tablero de 2440 × 1220 fuera la medida de todas las fotos y muestras de la web?
- La luz que llega al canto es la idea buena. ¿Qué pasa si dura 4 s y ocupa la mitad de la pantalla en vez de una franja?

---

## Notas de la ejecución

- Método: un solo contexto, delegado y de solo lectura, con el aviso de degradado. No se ejecutó `impeccable detect` ni
  se abrió el navegador (instrucción del jefe). Para ver de cerca las capturas de página completa las recorté en
  imágenes temporales en el scratchpad; no se tocó nada del proyecto.
- Snapshot no guardado en `.impeccable/critique/` (ejecución delegada).
- Questions skipped: delegated run.
