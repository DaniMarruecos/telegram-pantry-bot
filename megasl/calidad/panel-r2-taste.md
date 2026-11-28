# Panel ronda 2 · crítico en frío con Taste y copy-taste · portada A2

Fecha: 28-11-2026. Diseño: `diseno/salto/A2/` (capturas a 1440 y 390, `index.html`).
Calibración: `diseno/gusto-daniel.md`. La jerarquía (`estrategia/portada-jerarquia.md`) no se juzga: orden,
bloques y textos que fija ahí se dan por buenos. Cuando algo de esa jerarquía choca con una regla, va marcado
**[aprobado]** y queda solo como nota, sin arreglo.

Reglas de Taste que **no** aplico porque el cliente manda: teléfono, dirección completa, CIF y correo reales
(regla 9); pies «foto de muestra» (regla 1 y `copy.md`, sample notes); la estantería asomando en la primera
pantalla (regla 3, la pide la jerarquía); la portada sin barra de móvil ni momento repartido (Daniel pidió un
solo movimiento fino).

## Veredicto

La entrada es lo mejor que ha salido para MEGA: una letra, tres tamaños, color de melamina, nada pintado de otro
color, el material a sangre. Ya no huele a plantilla de negocio local. **Pero quedan huellas, y están todas de
la estantería hacia abajo.** A partir de ahí la página se convierte en un documento alineado a la izquierda,
con la mitad derecha vacía en tres secciones seguidas. Las únicas dos fotos son stock reconocible, y la del canto
ni siquiera es del material que vende MEGA. En el texto hay dos frases de manual y un precio con «+ IVA» que de
cara a particulares es un problema legal, no de gusto.

copy-lint (`copy-lint.mjs --kind place`): 0 FAIL, 0 WARN, 394 palabras. **No vale como aval:** sus listas son
en inglés y no ve las muletillas en español. La revisión de abajo está hecha a mano.

## 1. Huellas de IA o de plantilla que quedan

| # | Zona | Huella | Regla |
|---|---|---|---|
| H1 | Cabecera | «Pide precio» con contorno en la cabecera y relleno en la entrada: la pareja de botón fantasma y botón lleno de cualquier SaaS. En el móvil, además, la misma acción sale dos veces en 600 px y la cabecera queda apretada (marca, caja y «Menú»). | `sections.md` §4 Place, «SaaS furniture (a filled-plus-outline pair)», «one button style»; `copy.md` regla 5 (en el móvil, solo el botón de la entrada) |
| H2 | Estantería | Siete filas con filete de lado a lado, el nombre a la izquierda, el dato en gris a la derecha y una flecha → en cada fila. Es el «índice con flechas» de las plantillas Framer de 2024-2026. A 1440 hay unos 700 px de vacío entre el nombre y el dato, y la lista se lee como una tabla: lo que suspendió el primer diseño («cajas y tablas»). | `copy-tells.md` y `tells.md`, «an arrow after each link's words, whatever the link»; `gusto-daniel.md` suspenso 1. Choca con el punto 4 de `decision-r1.md`, que pidió la flecha: hay que decidirlo. |
| H3 | Estantería | Siete productos y ninguna foto. Encimeras, puertas lacadas y cubrerradiadores son cosas que se compran con los ojos, y aquí son una línea de texto gris. | `SKILL.md` §2 Place («photographs lead»); `sections.md` §4, composición `strip`; `gusto-daniel.md` («fotos grandes») |
| H4 | Profesionales | Una franja de titular grande, párrafo y enlace sobre fondo liso, con las columnas 10 a 12 vacías (unos 800 px a 1440). Es la «banda de CTA» de plantilla: un bloque corto solo en una pantalla vacía. | `layout-v4.md` §2 (*fill* 0,55, «a short block is merged or given its picture») y §4 («no dead space beside a short text»); `check.mjs` `sparse` |
| H5 | La gente | La reseña ocupa unos 300 px arriba a la derecha de una foto de unos 720 px de alto. Debajo quedan 400 px de vacío. | `layout-v4.md` §4, «no dead space beside a short text» |
| H6 | Tramo de 2900 a 6000 px (1440) | Profesionales, la gente y el cierre van los tres alineados a la izquierda con la derecha vacía. La retícula de 12 columnas deja de trabajar y la página se lee como un Markdown largo: misma voz visual en tres secciones seguidas. | `sections.md` §4, «Designed variety», «neighbours never the same» |
| H7 | Foto del canto | Contrachapado con taladros de bisagra y serrín, con la gama cálida desaturada de cottonbro (Pexels). Es la foto de material que sale en cientos de webs de carpintería. Además es el material equivocado: MEGA vende melamina y aglomerado con canto, y el dato de al lado es «melamina blanca desde 29,99 €». | `photos.md`, «never a near fit», «one visual world»; `gusto-daniel.md`, «material real» |
| H8 | Foto de la gente | El carpintero barbudo en la sierra de mesa, con taller de ladrillo y luz de ventana: el «artesano» de banco de imágenes por excelencia. El pie habla de «Santiago y Eugenio», pero en la foto sale un solo hombre, que el lector tomará por Santiago. | `photos.md`, «no face shown as the client's staff»; `SKILL.md` §6, «stock photographs passed off as the client's people» |
| H9 | Pies de foto | Dos estilos de pie distintos: el del canto es una etiqueta oscura encima de la foto (la «chapa de Instagram») y el de la gente es texto pardo debajo. Un sistema, dos formas. | `sections.md` §4, «words on a photograph» nunca en un *place*; `SKILL.md` §5, «One system» |
| H10 | Cierre | «Dinos qué necesitas y le damos forma» es la frase de manual de carpintería y de agencia («damos forma a tus ideas»). Si le pones el nombre de otro taller, sigue valiendo. **[aprobado]** | `copy-voice.md` §6.2 (prueba del rival); `copy.md` «Banned: metaphors» |
| H11 | Pie | «Ven al almacén / Habla con nosotros / Lo que hacemos» son los rótulos imperativos y simpáticos de los pies hechos por IA («Visit us / Talk to us / What we do»). | `copy-tells.md`, la voz de la casa; `copy.md`, el pie lleva hechos |
| H12 | Texto entero | Racha de listas de tres con la misma cadencia «A, B o C»: la entrada (encimera, puertas, cubrerradiador), Mecanizado, Encimeras (tres y luego cuatro), Profesionales (Excel, CSV o PDF), el cierre (foto, boceto o medidas). Son seis en 394 palabras. Cada una es verdad, pero juntas suenan a máquina. | `copy-voice.md` §5, «lists of three: never in consecutive sentences» |
| H13 | Texto | «Canteamos también…» sale dos veces con la misma forma (en la balda de Corte y en Profesionales). | `copy-tells.md`, repetición como tic |

No hay huellas de primera generación: ni palabras de relleno, ni rayas, ni exclamaciones, ni franja de cifras,
ni rótulos encima de cada sección, ni titulares partidos en dos. Eso ya está limpio.

## 2. El texto, frase a frase

| Dónde | Frase | Juicio | Arreglo |
|---|---|---|---|
| `<title>` | «Maderas Eugenio García \| Almacén de tablero en Vallecas» | Bien: categoría y lugar. | — |
| Entrada, H1 | «Maderas Eugenio García» | **[aprobado]** Según `copy.md` regla 1, el H1 nombra la categoría. La frase de al lado lo compensa. | — |
| Entrada | «Tablero de 2440 × 1220, cortado y canteado a la medida que traigas, en Puente de Vallecas desde 1989.» | **[aprobado]** «a la medida que traigas» es voz de mostrador, muy buena. Dos notas: (1) 2440 × 1220 es la medida estándar que vende cualquier almacén, así que el dato duro no distingue (lo que distingue es el sitio y el año); (2) aquí va sin «mm» y en la balda «Tablero» va con «mm»: el mismo dato con dos formas, y repetido. | Si se toca la jerarquía: escribir el dato igual en los dos sitios («2440 × 1220 mm»). |
| Entrada | «O te hacemos la encimera, las puertas o el cubrerradiador.» | **[aprobado]** Empezar por «O» suena a habla, y está bien. Es la primera de las seis listas de tres. | — |
| Entrada | «Pide precio» / «Escríbenos por WhatsApp» | Verbo y objeto, claros. | — |
| Foto 1, pie | «Foto de muestra: aquí irá vuestro canto.» | «vuestro canto» se puede leer como «vuestra canción», y no sigue la fórmula de Daniel («aquí iría una foto vuestra de…»). | «Foto de muestra: aquí iría una foto vuestra de tablero cortado y canteado.» |
| Rótulos | «Lo montas tú» / «Te lo hacemos» | Lo mejor del texto: claro, propio, tú frente a nosotros. | Mantener. |
| Balda Corte | «Corte recto gratis si son pocas piezas.» | «pocas» es una evasiva: el particular no sabe si 12 piezas son pocas. | «Corte recto gratis hasta N piezas.» cuando MEGA confirme N. |
| Balda Corte | «Canteamos también piezas con curvas.» | El «también» sobra y se repite en Profesionales. | «Canto también en piezas curvas.» o «Ponemos canto a piezas con curvas.» |
| Balda Tablero | «2440 × 1220 mm. Melamina blanca desde 29,99 € en 10 mm, IVA incluido.» | Bien: precio real. Repite la medida de la entrada. | «Melamina blanca de 10 mm, desde 29,99 € con IVA.» (la medida ya está arriba). |
| Balda Mecanizado | «Taladros de bisagra, canales e ingletes, hechos en el taller.» | Concreta. «hechos en el taller» es lo único que dice que se hace en casa: se queda. | — |
| Balda Encimeras | «De madera maciza, laminadas o de compacto, para la cocina, el baño, la lavadora o el escritorio.» | La serie no es paralela (de + nombre, adjetivo, de + nombre) y se encadenan dos listas en una frase. | «Maciza, laminada o de compacto. Para cocina, baño, lavadora o escritorio.» |
| Balda Puertas | «23 modelos, desde 182 € + IVA la puerta, a partir de 5 puertas.» | Se repite «puerta». **«+ IVA» delante de particulares:** la ley de consumidores (TRLGDCU, arts. 20 y 60) pide el precio final con impuestos cuando se anuncia un precio. Además, en la misma lista conviven dos formas de dar el IVA. | «23 modelos, desde 220,22 € la puerta con IVA (mínimo 5).» Que el asesor de MEGA confirme el criterio. |
| Balda Cubrerradiadores | «10 modelos, en madera o lacados.» | No es paralela («en madera» frente a «lacados»). | «10 modelos, de madera o lacados.» |
| Balda Armarios | «Empotrados y vestidores, en nuestra web armariosmadrid.online.» | Bien. | — |
| Profesionales, H2 | «¿Eres carpintero o montador?» | **[aprobado]** Taste no admite preguntas como titular (`copy.md`, Banned), pero esta llama al público por su nombre y funciona. | — |
| Profesionales | «Mándanos el despiece en Excel, CSV o PDF, o una foto de la hoja, y lo pasamos por el programa de optimización de corte del taller.» | Buena: cuenta el mecanismo en una frase larga, con la doble «o» natural de quien habla. | — |
| Profesionales | «Canteamos también en madera maciza, hasta 15 mm.» | Ambigua: ¿el canto es de madera maciza de 15 mm, o se cantea tablero macizo de hasta 15 mm de grueso? Un profesional se para aquí. Y otra vez «también». | «Ponemos canto de madera maciza de hasta 15 mm.» (confirmar qué significa). |
| Profesionales | «Te damos el plazo con el precio.» | Promesa concreta y comprobable. Muy bien. | — |
| Profesionales, enlace | «Mándanos tu despiece» | Repite el «Mándanos» con el que empieza el párrafo, dos líneas más arriba. | Abrir el párrafo con «Pásanos el despiece…» y dejar el enlace como está. |
| Gente, rótulo | «La gente de Mendívil» | Quien no conoce MEGA no sabe que Mendívil es la calle (la dirección solo sale en el pie). Además huele a etiqueta inventada. | «Santiago y Eugenio, en el taller» (con permiso, pregunta 15), o «En la calle Mendívil». |
| Gente, pie | «Foto de muestra: aquí irá una vuestra, Santiago y Eugenio en el taller.» | Con la coma, «Santiago y Eugenio» se lee como si se les hablara a ellos. Y la foto enseña a un solo hombre. | «Foto de muestra: aquí iría una foto vuestra de Santiago y Eugenio en el taller.» |
| Gente, reseña | «Estamos encantados con la puesta en marcha… que demostraron ser.» | Real y algo torpe, que es justo lo que da credibilidad (copy-taste: «rough real quotes beat polished ones»). No tocar ni una coma. | — |
| Gente, origen | «Reseña en Google de nuestra ficha Armarios Madrid Online, mayo de 2026. La ficha tiene 4,3 sobre 5, con 54 reseñas.» | Suena a acta: «ficha» sale 3 veces en tres líneas contando el enlace, y «Armarios Madrid Online» 2. No dice que esa marca es de MEGA hasta que aparece «nuestra». | «Reseña de Google, mayo de 2026, en Armarios Madrid Online, nuestra marca de armarios: 4,3 sobre 5 con 54 reseñas.» |
| Gente, enlace | «Ver las reseñas de la ficha Armarios Madrid Online en Google» | Largo y repetido. | «Ver las 54 reseñas en Google ↗» |
| Cierre, H2 | «Dinos qué necesitas y le damos forma» | **[aprobado]** Es la frase más de plantilla de toda la página (ver H10). | Si se reabre: «Mándanos las medidas y te damos precio». |
| Cierre | «Una foto, un boceto o unas medidas apuntadas nos valen para empezar.» | Muy buena: humana, concreta, y quita miedo a pedir. | — |
| Pie, rótulos | «Ven al almacén» / «Habla con nosotros» / «Lo que hacemos» / «Legal» | Ver H11. | «Almacén» / «Contacto» / «Productos» / «Legal». |
| Pie | «Metro Puente de Vallecas, bus 141, al lado de la M-30.» | Excelente: nombres propios. | — |
| Pie y menú | «Llámanos antes de venir.» | Es un detalle raro y verdadero, de los que dan credibilidad. Pero sin el porqué ni el horario parece que el almacén no abre al público. | Añadir el motivo real (confirmar con MEGA) y el horario en cuanto esté confirmado. |
| Pie | «Maderas Eugenio García SL, CIF B79302261. Fotos de muestra de Pexels: …» | Correcto con lo que pide el cliente. | — |

## 3. Arreglos por prioridad (uno por línea)

1. **P1 · Legal:** pasar «182 € + IVA» a precio final con IVA y dar todos los precios igual («con IVA»); que el asesor de MEGA lo confirme.
2. **P1 · Foto del canto:** cambiar la muestra de contrachapado taladrado por tablero de melamina o aglomerado apilado con el canto visible, el material que se vende.
3. **P1 · Estantería sin fotos:** añadir bajo «Te lo hacemos» una tira de 4 detalles 1:1 (canto, encimera, puerta lacada, cubrerradiador), de muestra con su pie, sin tocar el orden aprobado.
4. **P1 · Mitad derecha vacía:** darle a Profesionales su imagen en las columnas 8 a 12 (una hoja de despiece a mano o un plano de corte del programa, en foto fija) para que la franja deje de ser una banda de CTA.
5. **P2 · Un solo estilo de botón:** quitar el contorno de «Pide precio» en la cabecera (palabra subrayada como el resto del menú, o botón relleno pequeño) y ocultarlo en el móvil mientras se vea el de la entrada.
6. **P2 · Flechas:** quitar la flecha de cada balda y marcar el enlace con el subrayado del nombre en reposo, o quedarse con flecha solo en Armarios (↗, la única que sale fuera). Hay que decidirlo frente al punto 4 de `decision-r1.md`.
7. **P2 · Hueco de la gente:** bajar la reseña al pie de la foto (`align-content: end`) o subirla a tamaño L, para que no queden 400 px vacíos debajo.
8. **P2 · Un solo estilo de pie de foto:** el del canto, debajo de la foto, en S pardo como el de la gente, sin etiqueta oscura encima.
9. **P2 · Foto de la gente:** buscar una muestra sin cara de modelo (manos en la escuadradora, dos personas de espaldas) para que nadie la tome por Santiago.
10. **P3 · Origen de la reseña:** dejarlo en una línea sin repetir «ficha» y que el enlace diga «Ver las 54 reseñas en Google».
11. **P3 · Rótulo «La gente de Mendívil»:** cambiarlo por los nombres («Santiago y Eugenio, en el taller») o por «En la calle Mendívil».
12. **P3 · Pies de foto:** usar la fórmula literal de Daniel («aquí iría una foto vuestra de…») en los dos.
13. **P3 · Gramática de las baldas:** series paralelas en Encimeras y Cubrerradiadores, y fuera los dos «también».
14. **P3 · 15 mm:** aclarar si es el canto macizo o el grueso del tablero.
15. **P3 · Pie:** rótulos con nombre de cosa («Almacén», «Contacto», «Productos»), y el porqué de «Llámanos antes de venir».
16. **P3 · Listas de tres:** romper al menos dos (por ejemplo, Encimeras en dos frases y el cierre sin enumerar).
17. **Nota [aprobado]:** «Dinos qué necesitas y le damos forma» no pasa la prueba del rival. Si el arquitecto reabre el texto, «Mándanos las medidas y te damos precio».

## 4. ¿Quedan huellas?

**Sí.** No son de las de antes (palabras de relleno, colores en el titular, franjas de cifras). Son de
composición y de material: la estantería con flechas que parece una tabla, tres franjas seguidas con la
derecha vacía, el botón con contorno de SaaS y dos fotos de banco de imágenes, una de ellas del material
equivocado. Con los cuatro P1 y el botón (P2-5), la página pasa de «documento bien compuesto» a web con oficio.
