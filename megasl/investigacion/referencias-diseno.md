# Referencias de diseño — webs de oficio con gente detrás

Investigador de diseño · 28-11-2026 · Fuentes leídas con Parallel Search (`web_search` y `web_fetch`) ese día.

**Pregunta:** cómo se ve una web de oficio que transmite gente real, taller y seriedad.
**Punto de partida:** Daniel suspendió con un 1/10 el primer diseño (frío, técnico, de usted, letra condensada,
cajas, tablas, pinta de formulario). Busco lo contrario con pruebas, no con gustos.

**Cómo leer esto**
- Lo que cito entre comillas está copiado de la web en esa fecha.
- **Capturas (28-11-2026, segunda vuelta):** hechas a 390 y 1440 px de 7 webs: J. Muñoz, YTG, Blanquer,
  Maderas Pérez, deVOL, Sebastian Cox y Plykea. Tipografía y colores sacados del CSS calculado en el navegador
  (Playwright). Están en `scratchpad/oficina/diseno/capturas/`. Garde Hvalsøe, RAW Heartwood y Minimaal en Mooi
  siguen sin captura: su `www` redirige al dominio sin `www`, que el proxy no deja pasar. El resto de
  referencias solo se ha leído: texto, orden de la página, textos alternativos de las fotos y forma de pedir
  presupuesto.
- `[I]` = conclusión mía.

---

## 1. Las referencias

### España

**1. Ebanistería J. Muñoz (Badalona, desde 1960)** — https://ebanisteriajm.com/en/
- Gente: la página enseña una foto de "Father and son in the workshop, around 1986" junto a otra de
  "Father and son in the workshop today", con el titular "A craft handed down from one generation to the next".
- Producto: lista larga de trabajos reales descritos con materiales ("Oak and white kitchen with sideboard unit",
  "Custom kitchen under a Catalan vault").
- Presupuesto: "Tell us what you have in mind" con teléfono, WhatsApp y email a la vista, y la dirección del taller.
- **Visto en captura:** titulares en *Instrument Serif* 400 (66 px, interletraje -0,99 px) y texto en *Archivo*.
  Fondo blanco y gris piedra #F5F4F2, texto #101010 y #5C5A56, acento granate #75010F en botones y etiquetas.
  Las dos fotos (1986 y hoy) son reales y sin retocar: padre e hijo junto a la máquina, taller lleno de cosas.
  La sección de contacto **no tiene formulario**: el teléfono "609 34 77 78" va en grande como un titular,
  con un botón de WhatsApp y la dirección del taller. En el móvil, teléfono y WhatsApp siempre en la cabecera.
  Las fotos de trabajos son de móvil, con la garrafa de agua a la vista. Lo flojo: etiquetas en mayúsculas
  espaciadas encima de cada titular ("THE WORKSHOP", "PROJECTS") y tres tarjetas con icono, dos tics de plantilla.
  Capturas: `jm-portada-*.png`, `jm-generaciones-1440.png`, `jm-contacto-1440.png`.
- **Tomaríamos:** la pareja de fotos antes y ahora. MEGA lleva desde 1989: una foto antigua del almacén
  junto a una de hoy cuenta 37 años sin escribir ni una cifra. `[confirmar: ¿tienen fotos antiguas?]`
- Ojo: la versión en español cacheada (ebanisteriajm.com) es la web antigua; la nueva es la de /en/.

**2. YTG Wood Works (Sada, A Coruña)** — https://ytgcarpenter.com/
- Taller: sección "Taller en Sada" con fotos descritas como "Escuadradora de panel en el taller",
  "Máquinas de mecanizado y almacenaje de madera", "Fachada acristalada del taller".
- Materiales: una línea por madera ("Roble. Resistente, expresivo y con una veta que aporta carácter").
- Presupuesto: "No importa si tienes los planos definitivos, un render, un boceto o simplemente una idea".
  Cada servicio del pie enlaza al formulario con el interés ya marcado (`/contacto?interest=cocinas`).
- Reseñas con voz real: "han sido serios, van cuando dicen e hicieron el trabajo todo de corrido".
- **Visto en captura:** todo en *Inter* (h1 de 48 px a 700), negro #171717 sobre #FAFAFA, franja marrón #9A7B4F,
  botones con radio de 8 px y etiqueta en píldora ("Nuestros servicios"). La portada abre con el logo solo en
  pantalla blanca y una cinta de logos de clientes (Loewe, Abanca, Inditex). Tarjetas de servicio con foto e
  icono superpuesto. **El formulario de contacto tiene 19 campos**, con NIF, razón social y dirección de
  facturación: justo el "aspecto de formulario" que suspendió Daniel. Capturas: `ytg-portada-*.png`,
  `ytg-contacto-*.png`.
- **Tomaríamos:** el formulario que llega ya sabiendo de qué producto vienes, y la frase de "un boceto vale".
- Descartamos: la tira "22 años de experiencia · Fabricación propia · Equipo especializado" (muletilla de plantilla).

**3. Maderas y Chapas Blanquer (Valencia, desde 1921)** — https://www.blanquer.com/
- Gente: tres miembros de la familia con nombre, cargo y una frase suya en portada.
- Producto: catálogo de especies y tienda con precios ("Rodajas abedul… desde 16,00 € hasta 45,00 €").
- Extra: visita virtual 360º del almacén.
- **Visto en captura:** la portada es una foto de **su propia nave** con el rótulo; la sección Historia lleva
  una foto antigua de la fachada con el cartel pintado a mano. Retrato redondo de Luis Blanquer con su frase.
  Titulares en *LUZSANS* en mayúsculas (48 px a 800), menú en *Montserrat*, acento naranja #D97941, grises
  #7A7A7A y #2A2A2A. Formulario corto: nombre, email, mensaje. Capturas: `blanquer-*.png`.
- **Tomaríamos:** caras con nombre y una frase dicha por ellos, y la visita al almacén.
- Descartamos: portada saturada de galerías de ferias y ayudas; mayúsculas por todas partes.

**4. Maderas Pérez (Madrid, Malasaña)** — https://www.maderas-perez.es/ (ya analizada en `competencia.md`)
- Proceso en cinco pasos con su propio lenguaje: "Elige el material / Pon tus medidas / Dinos dónde lo quieres
  / Paga / A currar".
- **Visto en captura:** la portada abre con **las dudas reales del cliente** escritas a mano sobre la foto:
  "¿Me tengo que llevar todo el tablero?", "¿Me cabe en el coche?", "¿Me lo llevan?". Debajo, los tableros
  como muestras (OSB, contrachapado, plastificado, macizo) sobre fondos de color. La página de pedido lista seis
  pasos ("Dinos las medidas y el material… Te lo enviamos") junto a un móvil con su propia herramienta:
  pestañas Materiales y Medidas, filas de unidades, largo y ancho, "Añadir medida". El formulario de contacto
  pide nombre, email, teléfono y "Escribe aquí tu pedido con las medidas y características". *Roboto*, azul
  petróleo #1E86A2 y #165D71, fondo #F6F4F1. Lo flojo: tarjetas con sombra y fotos de banco en servicios.
  Capturas: `perez-portada-*.png`, `perez-pedido-*.png`.
- **Tomaríamos:** pasos cortos dichos como se diría en el mostrador. Es el registro que buscamos para el corte.

### Reino Unido

**5. deVOL Kitchens** — https://www.devolkitchens.co.uk/
- Fotos: cocinas vividas, con cacharros, plantas y comida. Los textos alternativos describen escenas, no
  productos ("Adorned with a delicious bottle of wine, drinking glasses, hors d'oeuvres…").
- Precio: horquilla por línea de cocina ("The Real Shaker Kitchen $20,000–$60,000").
- Presupuesto: página "Our Kitchen Design Service" con lo que necesitan de ti: dirección, plazos, presupuesto
  orientativo y "a simple hand-drawn plan" con un enlace a un artículo y vídeo de cómo dibujarlo.
  Cita de 2-3 horas y sales con planos y presupuesto desglosado.
- **Visto en captura:** una sola familia serif, *EB Garamond* (400 y 500, cursiva para los precios), con
  *Gill Sans Nova* (Typekit) fina solo para etiquetas pequeñas. Fondo blanco, texto gris #595959, negro #121212,
  franja de menú #F2F2F2. Sin cajas, sin sombras, sin radios: una rejilla de cuatro fotos casi cuadradas y
  debajo de cada una nombre, horquilla de precio en cursiva y una frase. **Todo el color lo ponen las fotos.**
  La página del servicio de diseño es texto corrido en desplegables, sin formulario: se pide por email.
  Capturas: `devol-*.png`.
- **Tomaríamos:** la lista "lo que nos tienes que traer" y la guía de cómo medir. Para encimeras y armarios
  de MEGA es el camino más corto a un presupuesto cerrable.

**6. Sebastian Cox (Margate)** — https://www.sebastiancox.co.uk/commission
- Proceso: diseño (con "a design fee equivalent to 10%"), materiales, producción ("a 12 week lead time"),
  precio ("50% deposit… the remaining 50% when the piece is ready"), entrega y cuidados.
- Honestidad con el material: "We happily use wood with shakes, knots, ripple and waney edges".
- **Visto en captura:** la portada es el menú: tres verbos gigantes en serif rojo sobre una foto aérea de
  bosque ("Buy / Commission / Collaborate"). Rojo #AA1414 y melocotón #FFE2CF como fondo de página, texto
  #4E3013. Texto en *freight-sans-pro* (Typekit). Los titulares piden *Cormorant Garamond*, que en la captura
  no cargó. Las fotos de producto de la página de encargo tampoco cargaron en el navegador sin cabeza.
  `[confirmar en un navegador normal]`. Capturas: `cox-*.png`.
- **Tomaríamos:** contar el proceso con números reales y avisar de lo que la madera hace. Para MEGA:
  plazo de corte, mínimo de piezas gratis, qué pasa con los sobrantes. `[confirmar con el negocio]`

**7. Pluck (Londres)** — https://www.pluck.co.uk/the-workshop/
- Taller: cuentan la historia del edificio ("pre World War One, Super Relm lathes were made here").
- Fotos de gente trabajando: "A cabinet maker chiselling wood in a large workshop", "two people
  assembling kitchen cabinets".
- Botón: "Start a Conversation About Your Kitchen", en vez de "Contacto".
- **Tomaríamos:** la nave como personaje y un botón que suena a hablar con alguien. Calle Mendívil 24 tiene
  su historia `[confirmar]`.

**8. Naked Kitchens (Norfolk)** — https://www.nakedkitchens.com/pricing
- Precio: guía con cocinas reales desglosadas ("Main Cabinetry - £11,689 … Grand Total - £25,959 (inc VAT)
  + Fitting Cost - £7,440").
- Personalidad en las fotos: una cocina llena de perros, jueces con peluca, un caballo saltando una despensa.
- Historia: "Nestled on an old RAF base in Norfolk… a family-run business".
- **Tomaríamos:** el precio desglosado por trabajo hecho. MEGA ya publica uno (puertas lacadas a 201 € y 271 €).
  La fotografía de humor, no: para un almacén de barrio pesa más la verdad que el montaje.

**9. Uncommon Projects (Londres)** — https://www.uncommonprojects.co.uk/
- Dos niveles de servicio: "Bespoke… Measured, made and fitted by us" y "Core… supply-only".
- Casos con número de ficha ("CS46 A contemporary plywood kitchen in a grand Victorian farmhouse").
- Jornadas de puertas abiertas en el showroom.
- **Tomaríamos:** los dos caminos claros. Es justo el dilema de MEGA: "te lo cortamos y lo montas tú" frente a
  "lo hacemos y lo instalamos nosotros". Y las puertas abiertas en Mendívil `[confirmar]`.

**10. Plykea (Londres)** — https://www.plykea.com/
- Producto acotado: frentes para muebles de IKEA, "using the same hinge cups and fixing holes".
- Menú con tres acciones a la vista: "Quote", "Showroom", "Samples".
- Plazos publicados: "4–6 weeks to manufacture and deliver".
- Origen: "Born from a problem we had ourselves".
- **Visto en captura:** menú con "QUOTE" marcado como primera opción; *Brandon Grotesque* para titulares y
  *Proxima Nova* para texto (Typekit). Azul marino #1E3246, crema #F7F4EB, rosa #FFD4CB en botones planos.
  La página de presupuesto da una horquilla ("typically cost £6,000–£12,000+") y explica paso a paso cómo
  sacar el enlace del plano de IKEA. La portada sale como 404 en el navegador sin cabeza y el formulario no
  se pinta: viene de otro dominio. Capturas: `plykea-presupuesto-*.png`.
- **Tomaríamos:** el menú con acciones en vez de secciones, y las muestras. Encaja con los frentes de armario
  en kit de MEGA.

**11. Vastern Timber (Wiltshire, desde 1904)** — https://www.vastern.co.uk/about-us
- Historia con detalles raros y ciertos: las curvas de las sillas Windsor, alas del avión Mosquito en la guerra,
  "owned and run by the Barnes family… four generations".
- Contacto: horario en tabla por sede y "Showroom visits by appointment only".
- **Tomaríamos:** un detalle de oficio verdadero vale más que diez adjetivos. Y el horario claro, que en MEGA
  hoy tiene tres versiones `[confirmar]`.

### Europa continental

**12. Garde Hvalsøe (Copenhague)** — https://gardehvalsoe.dk/en/founder-and-ceo/
- Los fundadores hablan en primera persona: "I secured assignments by going door to door", "there has to be
  room for a deer when I've been hunting".
- **Tomaríamos:** una página "quiénes somos" escrita por ellos, con anécdotas suyas. Con dos personas en MEGA,
  sus nombres y su voz son la marca.

**13. SPEKVA (Dinamarca, encimeras desde 1971)** — https://www.spekva.com/
- Catálogo de maderas con muestra de color por especie; guía de pedido en PDF; vídeo de mantenimiento.
- FAQ honesta: "we cannot disclose any standard prices"; plazo "about 3-4 weeks"; garantía de 30 años.
- **Tomaríamos:** la encimera como producto con su ficha, su guía de pedido y su cuidado. MEGA hace encimeras
  y hoy no tienen página `[confirmar materiales]`.

**14. Houthandel van Steen (Ámsterdam, almacén de madera)** — https://www.manmadefurniture.nl/worktops
- Pedido de encimera en seis puntos: medidas en milímetros, madera, grosor, estilo, canto vivo y montaje.
- Consejo de oficio dentro del pedido: "a long worktop that's only supported by 4 legs… needs a thickness of at
  least 35mm, to stop the worktop from sagging".
- Plazo: "usually… within 2-3 weeks". Se pide por email con esos datos.
- **Tomaríamos:** el formulario de encimera como una conversación con el carpintero, con su consejo al lado de
  cada campo.

### Japón

**15. Nakagawa Mokkougei (Shiga)** — https://nakagawa.works/about
- Tres generaciones explicadas con fechas; el actual maestro con su biografía.
- Materiales: cada madera con su uso ("吉野杉… 酒器として" — el cedro de Yoshino, para vasos de sake).
- **Tomaríamos:** cada tablero de MEGA con su uso real (hidrófugo para baño y cocina, OSB para obra, etc.).

**16. Time & Style Factory (Hokkaido)** — https://www.timeandstyle.com/time-style-factory
- Seriedad con datos: "approximately 30 craftsmen", compran, sierran y secan su madera, miden la edad del árbol.
- **Tomaríamos:** el tono serio y concreto. Sin adjetivos, con hechos.

**17. Takumi Woodwork (Niseko)** — https://takumi-woodwork.com/
- Tamaño dicho sin complejos: "The team is five people", "workshop downstairs and showroom upstairs".
- Reseñas que nombran a la persona ("Louis was extremely honest, helpful and clear").
- Humor de taller en Instagram: "We make furniture. Furniture makes sawdust…" (acaban haciendo briquetas).
- **Tomaríamos:** decir "somos dos" como virtud. Que el cliente sepa con quién va a hablar.

**18. Oak Village (Takayama, desde 1974)** — https://www.oakv.co.jp/en/about/
- Historia de los cinco fundadores: aprendieron un año en la escuela técnica y montaron el taller en un granero.
- **Tomaríamos:** la historia de origen contada con lo que costó, no con lo bonita que es.

### Estados Unidos y otros

**19. RAW Heartwood (West Chicago)** — https://rawheartwood.com/
- La mejor voz de toda la lista. "Golf balls, hammers, giant bolts, old fence wire, the occasional railroad
  spike — it's all in there."
- Profesional y particular en una frase: "A five-dollar scrap board buyer and a four-thousand-dollar slab buyer
  walk through the same door."
- Contacto: "Our full inventory isn't online… we'd rather talk through your project than guess at it."
- **Tomaríamos:** ese registro para MEGA. Un almacén que atiende igual al carpintero y al vecino que viene
  a por una balda.

**20. Goby Walnut (Oregón)** — https://gobywalnut.com/
- Presupuesto con tres caminos en dos frases: "Contact one of our wood enthusiasts for a quote. Know what you
  want? Order by phone, online, or stop by and see us."
- **Tomaríamos:** separar al que duda (te asesoramos) del que ya sabe (pide directo).

**21. Urban Specialty Woods (Nueva York)** — https://www.urbanspecialtywoods.com/
- Fotos que cuentan el sitio: "Outside front door… Barn door painted with the number 257", "Picture of owner,
  Harry Slutter, working".
- Reseñas que nombran a quien les atendió ("Huge thank you to Scott").
- **Tomaríamos:** la fachada del almacén y al dueño trabajando como fotos principales, no como adorno.

**22. Walnut Wood Works (Tennessee)** — https://walnutwoodworks.com/butcher-block-ordering-process
- Guía de medición de encimeras con gracia y precisión: vuelo estándar, hueco del fregadero con número de
  modelo, "Measure twice, cut once".
- Aprobación del plano antes de cortar: "We'll draw it all up to scale… before any cutouts are made."
- **Tomaríamos:** la guía de medida de encimera y de cubrerradiador. MEGA ya tiene la regla del cubrerradiador
  (+5 cm ancho, +3 cm alto, +5 cm fondo): es oro para esa guía.

**23. Minimaal en Mooi (Sudáfrica)** — https://minimaalenmooi.com/products/butcher-block-countertops
- Formulario que dice cuánto hace falta: "A first quote usually needs only six details… With all six, it comes
  back without back-and-forth."
- **Tomaríamos:** decir al cliente qué datos bastan para que el presupuesto llegue a la primera.

**24. Chesapeake Plywood (Baltimore)** — https://chesapeakeplywood.com/ — encontrada en navbar.gallery
- Tres salidas al final: "Get a quote", "Book a consultation", "For all other inquiries".
- Serie "Meet the Maker" con clientes carpinteros.
- **Tomaríamos:** la serie de clientes profesionales (un carpintero del barrio que compra en MEGA) `[confirmar
  permiso]`. Su estética es corporativa: no la copiamos.

---

## 2. Anti-referencias (pinta de plantilla o de IA)

Las guardo para enseñarle a Daniel lo que evitamos, con la prueba.

| Web | Lo que delata la plantilla |
|---|---|
| Carpintería Antonio Samper (Murcia) — carpinteriantoniosamper.es | Numeración "01 / 07" en servicios que no son una secuencia; etiquetas "Taller / 2026 · Roble · Trabajado a mano"; tira de cifras "36+ / 1.200+ / 3"; titular "Transformamos la madera en espacios únicos". |
| Carpintería Quintero Guerra (Marbella) — carpinteriaquintero.com | Bloque "Why choose…" con "01… 05"; frases genéricas de cualquier taller. |
| Hnos. Peláez (Huelva) — hermanospelaez.com | "No fabricamos muebles; creamos piezas con alma". Es el giro "no es X, es Y" que prohíben nuestras normas. |
| Fusteria Cano (Barcelona) — fusteriacano.com | "Experience, passion and innovation since 1988", "comprehensive solutions". |
| Cotswold Woodcrafts — cotswoldwoodcrafts.co.uk | Textos de la plantilla sin rellenar: "Kitchens Write a short description. Button". |

---

## 3. Patrones comunes de las buenas

1. **Personas con nombre y cara.** Fundadores en primera persona (Garde Hvalsøe), familia con su frase
   (Blanquer), reseñas que nombran a quien atendió (Takumi, Urban). `[I]` En MEGA, con 2 personas, es lo
   más fácil y lo que más diferencia.
2. **El sitio como personaje.** La fachada, la nave, su historia, abajo taller y arriba exposición (Pluck,
   Urban, Takumi, YTG). La dirección y el horario a la vista.
3. **Fotos de trabajo real, nunca de banco.** Gente trabajando con la máquina nombrada en el texto
   alternativo; cocinas usadas, con cosas encima (deVOL, Pluck). Encaja con la regla de `CLAUDE.md`.
4. **Un detalle de oficio verdadero en lugar de adjetivos.** Los clavos en los troncos (RAW Heartwood),
   las alas del Mosquito (Vastern), el grosor mínimo para que no combe (van Steen).
5. **El proceso con números reales**, y numerado solo cuando de verdad es una secuencia: plazo, señal,
   qué pasa con el sobrante (Sebastian Cox, Plykea, SPEKVA).
6. **Presupuesto que acepta poco y dice qué hace falta.** "Un boceto vale" (YTG), "plano a mano" con guía
   (deVOL), "seis datos bastan" (Minimaal), medidas en mm con consejo (van Steen). Llega con el producto ya
   marcado (YTG).
7. **Varios caminos de contacto según lo decidido que esté el cliente.** Llamar, WhatsApp, venir o
   escribir; "¿dudas?" frente a "¿ya sabes lo que quieres?" (Goby, J. Muñoz).
8. **Precio cuando se puede.** Horquillas (deVOL), desglose de trabajos (Naked), precios de catálogo
   (Blanquer). MEGA ya publica uno.
9. **Dos niveles de servicio claros.** Suministro o instalado (Uncommon Projects). `[I]` Es la columna
   vertebral posible de megasl.com: almacén y taller frente a carpintería instalada.
10. **Admitir límites.** "Usamos madera con nudos" (Sebastian Cox), "no damos precio estándar" (SPEKVA),
    "el inventario completo no está en la web" (RAW). Lo que se admite hace creíble lo demás.

## 4. Lo que el diseño tiene que evitar (de las skills instaladas)

Sacado de `frontend-design` (Anthropic) y de `reference/craft-floor.md` de Impeccable, leídas por dentro:
- El cliché de web "artesana" hecha por IA: fondo crema cerca de #F4F1EA, titular en serif y acento terracota
  cerca de #D97757. `[I]` Una web de madera cae ahí sola. El color tiene que salir de MEGA: sus melaminas,
  su fachada, su rótulo `[confirmar con fotos del negocio]`.
- Etiquetas en mayúsculas sobre cada titular, numeración 01/02/03 sin secuencia, tiras de cifras grandes,
  tarjetas iguales con icono, frases unidas con puntos medios, flecha "→" en cada botón.
- Una palabra del titular en cursiva o en otro color.
- Animaciones de entrada en cada sección. Un solo momento bien hecho vale más.
- El aspecto de formulario y tabla que suspendió Daniel: el formulario de presupuesto se escribe como una
  conversación (deVOL, van Steen, Minimaal), no como una hoja de cálculo.

## 5. Qué falta para cerrar la dirección visual

- **Capturas pendientes:** Garde Hvalsøe, RAW Heartwood y Minimaal en Mooi (hace falta el dominio sin `www`:
  gardehvalsoe.dk, rawheartwood.com, minimaalenmooi.com) y las referencias 7, 9, 13, 14, 17 y 21.
  Lista completa de dominios de la primera vuelta: ebanisteriajm.com,
  ytgcarpenter.com, blanquer.com, devolkitchens.co.uk, sebastiancox.co.uk, pluck.co.uk, nakedkitchens.com,
  uncommonprojects.co.uk, plykea.com, vastern.co.uk, gardehvalsoe.dk, spekva.com, manmadefurniture.nl,
  nakagawa.works, timeandstyle.com, takumi-woodwork.com, oakv.co.jp, rawheartwood.com, gobywalnut.com,
  urbanspecialtywoods.com, walnutwoodworks.com, minimaalenmooi.com, chesapeakeplywood.com,
  maderas-perez.es. Galerías: land-book.com (devuelve 403 también a `web_fetch`), recent.design,
  godly.website, styles.refero.design, navbar.gallery, footer.design, cta.gallery, fontinlogo.com.
- **Fotos de MEGA**: fachada, máquina mural, canteadora, exposición, las dos personas, trabajos terminados
  y, si existen, fotos antiguas (pregunta 8 de `negocio.md`).
- **Nombres** de las dos personas y permiso para salir en la web `[confirmar]`.

---

## 6. Lo visto en captura — principios para el director de arte

Copiar el principio, no la estética. Ninguna de estas webs es "la web de MEGA".

1. **El teléfono es un titular.** J. Muñoz pone el número en grande y un botón de WhatsApp, sin formulario.
   Para MEGA: 915 510 262 y WhatsApp (660 079 491 `[confirmar]`) visibles en cada página y fijos en la
   cabecera del móvil.
2. **El formulario pregunta lo que el carpintero necesita, nada más.** Pérez pide nombre, teléfono y
   "tu pedido con las medidas" y explica antes qué pasa después. YTG pide 19 campos con NIF y dirección de
   facturación: eso es lo que no hay que hacer. Los datos de factura, cuando haya pedido.
3. **La portada contesta las dudas del mostrador.** "¿Me cabe en el coche?" (Pérez) dice más que cualquier
   eslogan. Las preguntas reales de los clientes de MEGA salen de la investigación de clientes `[confirmar]`.
4. **Las fotos ponen el color; la interfaz se calla.** deVOL usa blanco, un gris y una sola familia de letra;
   el color es el de las cocinas. Sin cajas, sombras ni tarjetas con icono. Para MEGA: las melaminas, las
   cantoneras y la madera son la paleta.
5. **La foto verdadera gana a la bonita.** Padre e hijo en el taller en 1986 y hoy (J. Muñoz), la nave con
   su rótulo antiguo (Blanquer). Fotos de móvil bien encuadradas valen, si son de verdad.
6. **Una letra con carácter y otra que se lea sola.** Las serif que funcionan (Instrument Serif en J. Muñoz,
   EB Garamond en deVOL) van con una sans de texto tranquila o solas. `[I]` Ojo: serif más fondo crema es el
   cliché de IA que avisa `frontend-design`. Si va serif, el fondo y el acento salen de MEGA, no del crema.
7. **El menú como acciones.** Sebastian Cox convierte la portada en tres verbos; Plykea pone "Quote" primero.
   Para MEGA, algo como "Pide un corte", "Encarga a medida", "Ven a vernos" `[redactor]`.
8. **El precio, cuando existe, en la tarjeta del producto.** deVOL pone la horquilla en cursiva bajo cada
   cocina. MEGA ya tiene uno publicado: puertas lacadas a 201 € y 271 €.
9. **Lo que no se copia:** etiquetas en mayúsculas espaciadas sobre cada titular (J. Muñoz, deVOL), píldoras
   y tarjetas con icono superpuesto (YTG), titulares en mayúsculas (Blanquer, Pérez), tarjetas con sombra y
   fotos de banco (Pérez), la cinta de logos de clientes famosos (YTG).
