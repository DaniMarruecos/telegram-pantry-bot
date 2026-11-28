# Panel R1 · Taste · Portada A2 «El material»

Crítico en frío · 28-11-2026 · No he diseñado esta portada. Me atan las skills `design-taste-frontend` (Taste) y
`copy-taste`, y por encima de ellas `diseno/gusto-daniel.md`.

**Método.** Primero la calibración (`gusto-daniel.md`). Después la jerarquía aprobada
(`estrategia/portada-jerarquia.md`), que no juzgo: el orden de bloques y lo que lleva cada uno se dan por buenos.
Luego las cuatro capturas (`pantalla1-1440`, `pantalla1-390`, `captura-1440`, `captura-390`), troceadas para verlas
a tamaño real. Al final el `index.html`, y las notas (`nota.md`, `jerarquia.md`, `work/vueltas.md`) las leí las
últimas. Contrasté los textos con `contenido/textos/portada.md` y `negocio.md`.
**copy-lint** (`copy-lint.mjs index.html --kind place`): 0 FAIL, 0 WARN, 385 palabras. **No vale como aprobado:**
las listas del linter están en inglés, así que en una página en español casi no detecta nada. La lectura del texto
la he hecho a mano.

**Reglas de la skill que no aplico porque chocan con el cliente o con la jerarquía aprobada:** dirección con número,
CP, teléfono real y CIF (regla 9 y `copy.md`, Contactos); los pies de foto «Foto de muestra: aquí irá una vuestra…»
(regla 1: los decidió Daniel el 28-11, `megasl/CLAUDE.md`); «una sección por pantalla» y «nada de la siguiente
sección asoma» (`layout-v4.md` §2–3: la jerarquía pide que asome el filete); la visita en la pantalla 2 y la barra
de llamada del móvil en la portada (`sections.md` §4: la jerarquía los manda al pie); el H1 con la categoría (el H1
es el nombre por decisión del arquitecto); el «momento» obligatorio y los 12–20 fotos de un *place* (Daniel quiere
poco y sencillo). Tampoco juzgo los textos que la jerarquía fija literalmente: los marco con **[J]** y lo que digo de
ellos es una propuesta para el arquitecto, no un encargo para el diseñador.

---

## Veredicto en tres líneas

1. Está limpia y bien hecha: un solo sistema, tres tamaños, un peso, ninguna palabra coloreada, ni tarjetas, ni
   iconos, ni cifras inventadas. No queda ninguna de las huellas que Daniel ya ha suspendido explícitamente.
2. Pero **la portada entera es el mismo bloque repetido cinco veces**: titular grande en las columnas 1–6 y texto
   pardo en las 7–12. Con crema, serif y tinta parda, eso es el «editorial de oficio» que un modelo saca por defecto.
   Lo único que la haría de MEGA son las fotos, y las dos son de otra parte (chapa de una fábrica de Borneo y una
   foto de enciclopedia de aglomerado sobre negro).
3. El texto ya suena a «tú» y a mostrador en la mitad de las frases. La otra mitad suena a ficha técnica o a lista
   para el SEO, se repite (bisagras, canales e ingletes salen dos veces; la foto o el boceto, otras dos) y su titular
   más grande es una frase hecha de modelo que, además, aún está por confirmar.

---

## 1. Huellas de IA o de plantilla que quedan

| # | Huella | Zona (1440 / 390) | Regla que la prohíbe |
|---|---|---|---|
| H1 | **Un solo esqueleto para toda la página.** Entrada, profesionales, gente y cierre tienen la misma composición: titular en L a la izquierda y texto M a la derecha empezando en la columna 7. La estantería es lo mismo en forma de filas. Si bajas por la página, todos los cortes se ven iguales. | Toda la portada a 1440 (y≈120, 1430, 1890, 2510 en px CSS) | `sections.md` §4, *Designed variety*: «never two sections built round one picture… neighbours never the same». `copy-taste` §3 y `copy-voice.md` §3: «Pro pages are uneven», «Not the skeleton». Daniel, suspenso 4: «secciones de plantilla». |
| H2 | **Huecos muertos al lado de titulares cortos.** «Quien te atiende…» ocupa 3 líneas, la columna derecha baja ~600 px y debajo del titular quedan unos 430 px vacíos. Lo mismo, en menos, en «¿Eres carpintero…?» y en el cierre. | Bloque 4 a 1440 (y≈1990–2420); bloques 3 y 5 | `layout-v4.md` §4: «there is no dead space beside a short text». |
| H3 | **El H1 mide lo mismo que todos los H2 (52 px).** En la primera pantalla de 1440 asoma «Lo montas tú» al mismo tamaño que «Maderas Eugenio García»: hay dos titulares iguales en una sola pantalla y el nombre deja de mandar. En toda la página hay **seis** titulares de 52 px, uno por bloque y uno por grupo de la estantería. | `pantalla1-1440`, y≈780–830 | `layout-v4.md` §5: «each level at least 1.3x the next». La regla de Daniel (tres tamaños con papel fijo) no obliga a que el H1 y los títulos de grupo compartan tamaño: el sistema puede tener tres tamaños y aun así una sola L por pantalla. |
| H4 | **Crema + serif + tinta parda, sin acento.** #F3F3F0, Wittgenstein 400 y #26211C: es la paleta por defecto de una web «artesana premium» de 2025. La letra no es típica y se salva, pero el conjunto solo se distingue gracias a la foto. | Toda la página | `gusto-daniel.md`: «esto me valdría hace un año, ahora no». Ya lo dijo la crítica anterior (`critica-salto-2026-11-28.md`, A: «roza el cliché de crema + serif»). Sigue igual. |
| H5 | **Las fotos no son del oficio de MEGA ni casan entre sí.** El canto es chapa de contrachapado, con astillas y motas turquesa, no tablero de melamina ni MDF. La foto de la gente es una mano con dos trozos de aglomerado sobre fondo negro, con flash y de compacta: es una ilustración de Wikipedia metida en el sitio de «la gente». Las dos tienen luz y gradación distintas (pastel de día frente a naranja con flash). | Canto a 1440 (y 348–712) y a 390; bloque 4 | `photos.md`: «One visual world: one light, one grade»; «never a near fit, never mood in place of the subject». `sections.md` §4, The place: «a 4:3 photograph of people at work». Daniel: «fotos grandes», «material real», «documental». |
| H6 | **El titular «Quien te atiende en el mostrador es quien después corta tu tablero».** Es la fórmula de sinceridad que escribe un modelo: el propio `copy-registers.md` §12 la pone de ejemplo («the one who answers the phone also draws the box»). Si cambias el negocio («quien te atiende es quien amasa tu pan»), la frase sigue funcionando. Además está sin confirmar y va al tamaño más grande de su pantalla. | Bloque 4, H2 | `copy-voice.md` §6.2 (prueba del rival); `copy-taste` §1, integridad (no se publica como hecho lo que está por confirmar); `copy-tells.md`: «Invented specifics… detail produced as decoration». |
| H7 | **La prueba no respalda lo que dice el titular.** El titular habla de quien corta tu tablero, pero la reseña habla de montadores de armarios. La cita se ha recortado justo por donde decía «la puesta en marcha de los armarios de mi casa en Puente de Vallecas». Y «Leer las reseñas en Google» abre una ficha que se llama «Armarios Madrid Online». | Bloque 4 | `copy-taste` §4: «Proof sits beside its claim». `megasl/CLAUDE.md`: solo testimonios que el negocio dé por buenos, y tal cual. |
| H8 | **El botón relleno y el botón con borde juntos** en la cabecera del móvil («Pide precio» relleno y «Menú» con borde). | Cabecera a 390 | `sections.md` §4, *Never on a place*: «SaaS furniture (… a filled-plus-outline pair …)». |
| H9 | **Filetes de dos largos.** Los filetes de la estantería y el de encima del pie cruzan de un borde de la pantalla al otro (de 0 a 1440). El filete de la razón social se queda dentro del margen de 40 px. Así el texto va en una retícula y las rayas en otra. | Estantería y pie a 1440 | `layout-v4.md` §2: «A list may close each row with a 1px rule inside the content edges»; §4, bordes iguales. |
| H10 | **Bloque «CTA final» separado del pie.** «Dinos qué necesitas…» con su botón, 128 px de aire y debajo un pie de 4 columnas con rótulos grises: es el final de una landing de plantilla. | Bloque 5 y pie | `layout-v4.md` §2: «The close and the footer are one section… No separate closing band». |
| H11 | **Mismo destino, cuatro nombres.** Corte: «Corte de tablero» en el menú y en el pie, «Corte y canteado» en la balda. Armarios: «Armarios ↗», «Armarios, en nuestra web de armarios», «Armarios a medida (armariosmadrid.online)» y «En nuestra web de armarios, armariosmadrid.online». | Menú, balda, menú del móvil y pie | `copy.md`, Links: «never two different labels to one target»; «Each fact once… one wording». |
| H12 | **Titulares con punto y sin punto.** «Quien te atiende… tablero.» y «Dinos qué necesitas… forma.» llevan punto; «Lo montas tú», «Te lo hacemos» y el H1 no lo llevan. | Bloques 2, 4 y 5 | `SKILL.md` §5: «One system». |
| H13 | **El velo oscuro dura 2,4 s.** Empieza al 40 % de negro y tarda 2,4 s en irse, así que parece que la foto principal carga tarde, no que llegue la luz. | Canto, al cargar | `motion.md`: la entrada del hero dura «about 1.1 s, then the hero stands»; curva `--m-ease-enter`. |
| H14 | **Cortes y saltos de línea descuidados.** En el pie de 1440, «M-30» se parte en «M-» / «30» y «(Puente de / Vallecas)» se parte en dos líneas. A 390, la segunda línea del pie de foto del canto («canto.») queda cortada por el pliegue. | Pie a 1440; `pantalla1-390` abajo | `layout-v4.md` §4: «Nothing… is cut off». |
| H15 | **Hover a medias.** El botón solo cambia de color: no sube 1 px ni se hunde al pulsar. Los subrayados se aclaran o se oscurecen pero no se dibujan. Todos los enlaces del pie están subrayados todo el rato: 15 rayas en una franja. | Botones; pie | `motion.md`, tabla del hover (Button y Link: «nav and footer words rest bare»). |

**Huellas que ya no están (no tocar):** palabras de otro color, etiquetas encima de los titulares, rejilla de 3
tarjetas, pasos 01/02/03, tira de cifras, bloque de preguntas, iconos, degradados, emojis, flechas en cada enlace,
letra condensada, aspecto de formulario y teléfono en la primera pantalla.

---

## 2. El texto, frase a frase

«Suena a» = lo que delata. «A mostrador» = cómo lo diría Santiago a un cliente. Lo marcado `[confirmar]` no se
puede publicar como hecho hasta que MEGA lo confirme.

| Zona | Frase de ahora | Suena a | A mostrador |
|---|---|---|---|
| Cabecera | «Maderas Eugenio García» (y justo debajo el H1, igual) | En el móvil el nombre sale dos veces seguidas, a 50 px. Es el coste de la jerarquía; se acepta | — (se queda) |
| Entrada **[J]** | «Tablero de 2440 × 1220, cortado y canteado a la medida que traigas, en Puente de Vallecas desde 1989.» | Abre con una cifra de profesional y sin unidad (¿mm, cm?). El particular lee «venden tableros de 2440×1220» y acto seguido «a la medida que traigas»: parece que se contradice. «a la medida que traigas» es muy buena | «Te cortamos y canteamos el tablero a la medida que traigas. En Puente de Vallecas desde 1989.» (y la medida de 2440 × 1220 mm, en la balda «Tablero», que es donde se busca) |
| Entrada **[J]** | «O te hacemos la encimera, las puertas o el cubrerradiador.» | Bien: hablado. «las puertas» a secas no dice cuáles | «O te hacemos la encimera, las puertas lacadas o el cubrerradiador.» |
| Entrada | «Pide precio» · «Escríbenos por WhatsApp» | Bien: verbo y objeto | Se quedan |
| Entrada | «Una foto o un boceto a mano nos valen para empezar.» | La mejor frase de la página: suena a mostrador | Se queda. Es la que debe sobrevivir al duplicado del cierre |
| Pie de foto | «Foto de muestra: aquí irá una vuestra del tablero visto de canto.» | La decisión de Daniel se respeta. Pero va en el mismo S pardo que la ayuda y la fuente de la reseña, así que se lee como texto de la web y no como nota de maqueta. «una vuestra del tablero» se atasca | «Foto de muestra. Aquí irá una vuestra: el canto del tablero.» Y que tenga su propia clase `nota-demo`, para quitarla de golpe |
| Estantería | «Lo montas tú» / «Te lo hacemos» | Bien: propio, de mostrador, no lo diría otra web | Se quedan (cambia el tamaño, ver arreglos) |
| Balda | «Corte y canteado — Corte a escuadra gratis si son pocas piezas.» | «Corte… Corte» repetido. «si son pocas piezas» suena a evasiva sin la cifra `[confirmar nº]`. Del canteado no dice nada | «El corte recto no se cobra hasta X piezas. Canteamos en PVC, ABS o madera.» Sin X: «El corte recto, gratis si son pocas piezas: pregúntanos.» |
| Balda | «Tablero — 2440 × 1220. Melamina blanca desde 29,99 € en 10 mm, con IVA.» | Concreta y útil. «2440 × 1220.» suelto suena a ficha técnica | «Tablero entero de 2440 × 1220 mm. Melamina blanca desde 29,99 € en 10 mm, IVA incluido.» Aquí cabe la única confesión de la página, que viene de `portada.md` y es verdad del oficio: «Entero no entra en casi ningún coche; cortado, casi siempre sí.» |
| Balda | «Mecanizado — Bisagras, canales e ingletes. Cantos de formas y macizo hasta 15 mm.» | Lista de catálogo sin verbo. «Cantos de formas» y «macizo hasta 15 mm» son jerga: el vecino no los entiende | «Te hacemos los agujeros de las bisagras, canales e ingletes. Canteamos también piezas con curvas.» (el «macizo hasta 15 mm» queda para profesionales) |
| Balda | «Encimeras — De madera maciza, laminadas o de compacto, para la cocina, el baño, la lavadora o el escritorio.» | Dos listas en una frase y concordancias mezcladas («de madera maciza, laminadas o de compacto»). La segunda lista son literalmente las búsquedas de `busquedas.md`: se nota el SEO | «De madera maciza, laminada o compacto. También para el baño o encima de la lavadora.» `[confirmar materiales]` |
| Balda | «Puertas lacadas — 23 modelos, desde 182 € + IVA, a partir de 5 puertas.» | Concreta. Pero «+ IVA» al lado del «con IVA» de dos baldas más arriba confunde al particular, y «desde 182 €» no dice si es por puerta o por pedido | «23 modelos, desde 182 € la puerta, IVA aparte. Pedido mínimo, 5 puertas.» `[confirmar vigencia]` |
| Balda | «Cubrerradiadores — 10 modelos, en madera o lacados.» | Bien | Se queda |
| Balda | «Armarios ↗ — En nuestra web de armarios, armariosmadrid.online.» | «armarios… armarios»: dice dónde están, no qué son | «Empotrados y vestidores, en armariosmadrid.online.» |
| Profesionales **[J]** | «¿Eres carpintero o montador?» | Pregunta como titular (`copy.md` la prohíbe), pero la fija la jerarquía. Se acepta | — |
| Profesionales | «Mándanos el despiece en Excel, CSV o PDF, o una foto de la hoja, y lo pasamos por el programa de optimización de corte del taller.» | «programa de optimización de corte del taller» es de folleto: cinco palabras donde el oficio usa una | «Mándanos el despiece en Excel, CSV, PDF o una foto de la hoja, y lo pasamos por el optimizador.» |
| Profesionales | «Canteamos formas y madera maciza hasta 15 mm, y te hacemos el mecanizado: bisagras, canales, ingletes y falseados.» | Repite casi palabra por palabra la balda «Mecanizado»: el mismo dato dos veces a 600 px. Los dos puntos anuncian una lista de catálogo | Aquí sí va la jerga (es para profesionales), y se quita de la balda: «Canteamos curvas y macizo hasta 15 mm. Hacemos bisagras, canales, ingletes y falseados.» |
| Profesionales | «Te damos el plazo con el precio.» | Bien, pero se queda corta: el profesional quiere el plazo | «Te damos el plazo con el precio: un despiece suele estar en X días.» `[confirmar]` |
| Profesionales | Enlace «Mándanos tu despiece» | El párrafo empieza con «Mándanos el despiece» y el enlace repite la fórmula. Suena mecánico | Que el párrafo empiece con otra cosa («Pásanos el despiece…») y el enlace siga siendo «Mándanos tu despiece» |
| Gente | «Quien te atiende en el mostrador es quien después corta tu tablero.» | Ver H6: frase hecha de modelo, sin confirmar, y en L | Si MEGA lo confirma, con nombres, en M y sin titular: «En el mostrador te atiende Santiago, y él mismo te corta el tablero.» Sin confirmar, se quita |
| Gente | «Los operarios, con Santiago a la cabeza, estuvieron como grandes profesionales que demostraron ser.» | Real y basta: bien, eso es una cita de verdad. Pero cortada así pierde lo que la hacía humana | La cita entera de `portada.md`: «Estamos encantados con la puesta en marcha de los armarios de mi casa en Puente de Vallecas. Los operarios, con Santiago a la cabeza…» (permiso, pregunta 16) |
| Gente | «Reseña de Google, mayo de 2026. 4,3 sobre 5 en Google, con 54 reseñas.» | «Google» dos veces en una línea; dos frases de metadato seguidas | «Reseña de Google, mayo de 2026 · 4,3 de 5 con 54 reseñas.» `[confirmar cifra]` |
| Gente | «Leer las reseñas en Google ↗» | Lleva a la ficha «Armarios Madrid Online»: el que pulsa cree que se ha equivocado | «Leer las reseñas (la ficha sale como Armarios Madrid Online)», hasta que se resuelva la pregunta 21 |
| Cierre **[J]** | «Dinos qué necesitas y le damos forma.» | Metáfora (`copy.md` las prohíbe), pero es la frase de la web de siempre de MEGA pasada a tú. `copy-tells.md`: lo que escribe el propio cliente no es una huella. Se queda. Sobra el punto final | «Dinos qué necesitas y le damos forma» |
| Cierre | «Una foto, un boceto o unas medidas apuntadas nos valen.» | Es la frase de la entrada con otras palabras: un dato, dos redacciones | O la misma frase exacta de la entrada, o esta y la de la entrada se quita. Mejor esta en el cierre (añade «unas medidas apuntadas») y en la entrada la corta |
| Pie | «Ven al almacén» | Bien: dice lo que es | Se queda |
| Pie | «Habla con nosotros» · «Lo que hacemos» | Rótulos de plantilla («Talk to us», «What we do»): los lleva cualquier web | «Llama o escribe» · «Productos» |
| Pie | «Metro Puente de Vallecas, bus 141, al lado de la M-30.» | Muy bien: nombres propios y útil | Se queda (con guion que no se parta) |
| Pie | «Llámanos antes de venir.» | Bien. Sin el porqué suena a pega | Se queda hasta tener horario `[confirmar]` |

**Recuento.** Duplicados: bisagras/canales/ingletes (2), cantos de formas o macizo 15 mm (2), foto/boceto (2),
2440 × 1220 (2), Google en una línea (2). Jerga sin explicar para el particular: «cantos de formas», «macizo»,
«falseados» fuera del bloque de profesionales. Hay cero confesiones, y la que tiene el redactor («un tablero entero
no entra en casi ningún coche») es la frase más de mostrador de todo `portada.md` y no se ha usado. Palabras de
virtud, frases de dos fragmentos, «no X sino Y» y cierres con chiste: cero. Eso está bien.

---

## 3. Arreglos, por prioridad (uno por línea)

**P1: lo que hoy delata plantilla o IA**
1. Rompe el esqueleto único: deja el reparto 6/6 (titular en 1–6, texto en 7–12) **solo** en la entrada; los bloques 3, 4 y 5 llevan cada uno otra composición (ver 2, 3 y 4).
2. Bloque 4 (gente): la foto manda. Foto de taller documental a 4:3 en las columnas 1–7, y a su derecha, en 8–12, arriba, la cita en M y la fuente en S. El titular L «Quien te atiende…» desaparece; si MEGA lo confirma, vuelve como una línea M con nombres.
3. Bloque 3 (profesionales): una franja de lectura de ancho completo en las columnas 1–9. El titular L de una línea encima, el párrafo en M debajo con un máximo de 3 líneas y el enlace detrás, sin columna derecha. Se acaba el hueco muerto.
4. Bloque 5 y pie: un solo bloque de cierre (`layout-v4.md` §2). «Dinos qué necesitas y le damos forma» en L, la línea y los botones, y el pie justo debajo dentro del mismo bloque, sin 128 px de aire ni filete de tinta entre los dos.
5. Baja «Lo montas tú» y «Te lo hacemos» de L a M (siguen siendo tres tamaños). Con el filete de tinta debajo se leen como rótulos de grupo. Así en la primera pantalla solo hay una L, el nombre, y en la página quedan 4 titulares L en vez de 6.
6. Cambia la foto del canto por tablero de verdad: búsqueda en Commons de «particle board stack», «MDF stack», «Spanplatten Stapel» o «melamine board edge», a 2400 px como mínimo, encuadre lleno de canto y sin astillas. Si no aparece nada que pase a tamaño real, deja la de ahora, pero que no la acompañe la foto de la mano.
7. Quita la foto de la mano con aglomerado. En su lugar, foto de taller como pide la jerarquía «sin permiso»: búsqueda en Commons de «vertical panel saw», «Plattensäge», «edgebander» o «Kantenanleimmaschine» (la seccionadora o la canteadora, que es exactamente lo que hace MEGA), con luz de día y gradación parecida a la del canto.
8. Arregla H7: o la cita entera, armarios incluidos, con un titular o una línea que hable de montaje; o una reseña que hable de corte o de tablero. La de armarios no va debajo de «corta tu tablero».
9. Cabecera móvil: «Menú» como palabra sin borde (subrayado al tocar). «Pide precio» se queda como único botón relleno.

**P2: texto (lo que el diseñador puede cambiar ya)**
10. Balda «Corte y canteado»: «El corte recto, gratis si son pocas piezas: pregúntanos. Canteamos en PVC, ABS o madera.» (con el número de piezas en cuanto MEGA lo confirme).
11. Balda «Tablero»: «Tablero entero de 2440 × 1220 mm. Melamina blanca desde 29,99 € en 10 mm, IVA incluido. Entero no entra en casi ningún coche; cortado, casi siempre sí.»
12. Balda «Mecanizado»: «Te hacemos los agujeros de las bisagras, canales e ingletes. Canteamos también piezas con curvas.» La jerga queda solo en profesionales.
13. Balda «Encimeras»: «De madera maciza, laminada o compacto. También para el baño o encima de la lavadora.»
14. Balda «Puertas lacadas»: «23 modelos, desde 182 € la puerta, IVA aparte. Pedido mínimo, 5 puertas.» Y escribe el IVA igual en toda la estantería: «IVA incluido» o «IVA aparte», en palabras.
15. Balda «Armarios»: «Empotrados y vestidores, en armariosmadrid.online.»
16. Profesionales: «Pásanos el despiece en Excel, CSV, PDF o una foto de la hoja, y lo metemos en el optimizador. Canteamos curvas y macizo hasta 15 mm, y hacemos bisagras, canales, ingletes y falseados. Te damos el plazo con el precio.»
17. Una sola palabra por destino: «Corte y canteado» en el menú, la balda y el pie; «Armarios ↗» en el menú y en la balda, y «Armarios (armariosmadrid.online)» en el pie y en el menú del móvil.
18. Cierre: deja «Una foto, un boceto o unas medidas apuntadas nos valen» solo en el cierre, o deja exactamente la misma frase en los dos sitios; nunca dos redacciones del mismo dato.
19. Pie: «Habla con nosotros» pasa a «Llama o escribe» y «Lo que hacemos» a «Productos».
20. Reseña: «Reseña de Google, mayo de 2026 · 4,3 de 5 con 54 reseñas», y que el enlace avise de que la ficha sale como «Armarios Madrid Online».
21. Titulares sin punto final en toda la página («Dinos qué necesitas y le damos forma»).

**P3: oficio fino**
22. Filetes de la estantería y del pie dentro del margen de 40 px, del mismo largo que el de la razón social.
23. Velo de entrada: de 0,25 a 0 en 1,2 s con `cubic-bezier(.22,1,.36,1)`, para que se lea como luz que llega y no como foto que carga.
24. En el pie, «M‑30» con guion que no se parta (U+2011) y la dirección en dos líneas pensadas: «Calle Mendívil 24» / «28038 Madrid (Puente de Vallecas)».
25. Pie de foto del canto a 390 en una sola línea, para que el pliegue no la corte: «Foto de muestra: aquí irá vuestro canto.»
26. Notas de maqueta con su propia clase `nota-demo` (mismo S pardo, pero que se quiten con una sola regla), para que no se mezclen con la ayuda bajo el botón ni con la fuente de la reseña.
27. Botón: sube 1 px al pasar el ratón y se hunde 1 px con escala 0,985 al pulsar. Enlaces del pie sin subrayado en reposo y con la raya que se dibuja al pasar (`motion.md`).
28. Si con las fotos nuevas la estantería sigue pareciendo una tabla: al pasar por cada balda (o al tocarla en el móvil) se ve la foto de ese producto en un marco fijo a la derecha. Es una sola pieza, sin carrusel, y se prueba solo cuando haya fotos reales.

---

## Lo que hay que conservar

El sistema de tres tamaños, un peso y una familia; Wittgenstein (no es una letra típica y las cifras aguantan); el
color sin acento; «Lo montas tú» y «Te lo hacemos»; «a la medida que traigas»; «Una foto o un boceto a mano nos
valen para empezar»; la línea del metro y el bus; la estantería como lista de enlaces enteros; un solo movimiento;
`prefers-reduced-motion`; que no haya teléfono arriba. Eso ya está al nivel. Lo que falta es que la página deje de
repetir un molde y que lo que se ve en las fotos sea de MEGA.
