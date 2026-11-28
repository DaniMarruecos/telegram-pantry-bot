⚠️ DEGRADED: single-context (delegated read-only run: subagente sin herramienta de subagentes y con orden de no ejecutar scripts)

# Panel R1 · Crítica Impeccable de la portada A2 «El material»

Crítico en frío · 28-11-2026 · No he diseñado esta portada.

**Método.** Calibración primero: `diseno/gusto-daniel.md` y `estrategia/portada-jerarquia.md` (la jerarquía no se
juzga: se juzga si el diseño la sirve). Después las cuatro referencias que le gustan a Daniel (Huguet, Nakagawa,
Cumella, Union Boulangerie, a 1440). Después las capturas de A2 (`pantalla1-1440`, `pantalla1-390`, `captura-1440`,
`captura-390`, recortadas por tramos para verlas a tamaño real). Después `index.html`. Las notas del diseñador
(`jerarquia.md`, `nota.md`, `work/vueltas.md`) las leí **al final**. Rúbrica: `critique.md`, `critique-rubric.md`,
`craft-floor.md` y `layout.md` de la skill Impeccable.

**Evaluación B (detector): no ejecutada.** El encargo prohíbe ejecutar scripts, así que no hay `impeccable detect`
ni capa en el navegador. Lo mecánico (contraste, tamaños, ritmo, objetivos táctiles) lo he medido leyendo el CSS y
mirando las capturas. Sin instantánea guardada en `.impeccable/critique/` por el mismo motivo.

Coordenadas: en CSS px (las capturas están a 2x). «1440» = captura de escritorio, «390» = captura de móvil.

---

## Veredicto de especificidad (lo primero)

**El texto es de MEGA; la composición no.** Las frases son concretas y solo pueden ser de este negocio
(«2440 × 1220», «29,99 € en 10 mm», «Santiago», «Puente de Vallecas desde 1989»). Pero el mundo visual es el
predeterminado del «editorial tranquilo» de 2025-26: fondo crema, una serif, filetes finos, titular a la izquierda y
texto a la derecha. Quita los textos y sirve igual para un despacho de arquitectura, una panadería o un abogado.
**Prueba de la fontanería: pasa por las palabras y suspende por la composición**, igual que la A de la ronda
anterior. Lo único visual que es de MEGA es la foto de arriba, y esa foto no es de MEGA ni de su producto (chapa de
contrachapado de una fábrica de Borneo, en tonos rosa y verde azulado).

Oportunidad perdida: el tablero mismo. MEGA vende una pieza de proporción 2:1 (2440 × 1220) que se corta y se
cantea. Nada del sistema (proporción de las fotos, retícula, filetes) sale de ahí.

---

## Nota de la rúbrica (Nielsen, 0–4): 26/36 · **Buena (72 %)**

La heurística 9 se marca `n/a`: en la portada no hay formulario ni error posible (la regla de aplicabilidad de
`critique.md` lo permite). Para comparar con la ronda anterior, que puntuó sobre 40 con un 2 neutro en las
heurísticas que no se prueban: **28/40**.

| # | Heurística | Nota | Evidencia (zona y captura) |
|---|---|---|---|
| 1 | Estado del sistema | 3 | Las baldas se tiñen de chapa y subrayan el nombre al pasar el ratón; el foco de teclado es visible (`outline 2px`); el menú del móvil cambia a «Cerrar» con `aria-expanded`; los enlaces de maqueta avisan adónde llevarán en vez de romperse. Falta: en táctil no hay ningún estado de reposo que diga «esto se toca» (ver 6). |
| 2 | Lenguaje del mundo real | 3 | «Lo montas tú / Te lo hacemos» es como habla el mostrador. Se cuela jerga de oficio en la estantería, que es para todos: «Cantos de formas y macizo hasta 15 mm» (1440, balda Mecanizado, y≈1000) no lo entiende un particular; «canteado» tampoco se explica en ningún sitio. |
| 3 | Control y libertad | 3 | Menú visible en escritorio, nombre que vuelve a la portada, externos marcados con ↗ en SVG, menú del móvil que se cierra. El menú del móvil no se cierra con Esc ni devuelve el foco. |
| 4 | Coherencia | 3 | Tres tamaños, un peso y una forma de botón, respetados de verdad. Pero los enlaces se marcan de tres formas: subrayado al 35 % en el cuerpo y el pie, sin subrayado en el menú y **sin ninguna marca** en las baldas, que son los enlaces más importantes de la página. |
| 5 | Prevención de errores | 2 | «Leer las reseñas en Google» busca **«Armarios Madrid Online Calle Mendívil 24»** (`index.html`, bloque gente): lleva a la ficha de otro nombre comercial, y la nota 4,3 / 54 puede no ser de MEGA. El WhatsApp 660 079 491 está sin confirmar (`nota.md` §9) pero ya es un enlace vivo en cuatro sitios. Precios sin fecha presentados como hechos. |
| 6 | Reconocer antes que recordar | 3 | La estantería enseña las siete líneas con su dato, que es justo lo que pide la jerarquía. Pero las baldas parecen una tabla de especificaciones: ni flecha, ni subrayado, ni chevron (el esquema de la jerarquía para móvil lo dibuja: «Corte y canteado ›»). En 390 (y≈870–1860) nada dice que cada fila es un enlace. |
| 7 | Flexibilidad | 3 | Varios caminos al mismo sitio: menú, baldas, «Pide precio» ×3, WhatsApp y el atajo del profesional («Mándanos tu despiece» llega con «Soy profesional» marcado). |
| 8 | Estética y minimalismo | 3 | Limpia, sin adornos ni piezas que griten, color contenido. Le quitan el 4: **seis titulares a 52 px** que pesan lo mismo que el H1; cuatro bloques seguidos con la misma partición 6/6 y el mismo hueco de 128 px; columna izquierda vacía bajo «Quien te atiende…» (1440, y≈2060–2350, unos 290 px de nada). |
| 9 | Recuperación de errores | n/a | No hay formulario ni acción que falle en la portada. |
| 10 | Ayuda | 3 | Ayuda en el momento justo: «Una foto o un boceto a mano nos valen para empezar» bajo la acción, «Llámanos antes de venir» en el pie y en el menú, y el bloque del profesional dice los formatos que valen. |
| **Total** | | **26/36** | **Buena (72 %)** · 28/40 en la escala de la ronda anterior |

### Carga cognitiva: moderada (2 fallos de 8)
- ✅ Foco único en la primera pantalla, agrupación, una cosa cada vez, memoria de trabajo, revelado progresivo.
- ✅ Grupos de ≤4: «Lo montas tú» 3, «Te lo hacemos» 4.
- ❌ **Jerarquía visual de página:** el H1 mide lo mismo que los cinco H2. Con los ojos entrecerrados, lo que más pesa
  después de la foto es «Quien te atiende en el mostrador…» (tres líneas a 52 px, 1440 y≈1895–2060), no el nombre.
- ❌ **Opciones mínimas:** la primera pantalla de escritorio enseña 9 acciones (6 del menú, 2 «Pide precio» y
  WhatsApp). El menú lo pide la jerarquía; el segundo «Pide precio» idéntico, no (ver arreglo 7).

---

## ¿Sirve el diseño a la jerarquía aprobada?

| Pide la jerarquía | A2 | Evidencia |
|---|---|---|
| Nombre arriba a la izquierda + frase + una acción, sin teléfono ni dirección | ✅ | 1440 y≈120–310; 390 y≈80–390 |
| Foto del material a sangre, **~55 % del alto** | ⚠️ 40 % | `clamp(300px, 100svh − 536px, 520px)` da 364 px a 900 de alto |
| Que asome el primer filete de la estantería | ✅ en escritorio · ❌ en móvil | 1440: titular y filete a y≈785–850. 390: la pantalla acaba dentro de la foto cuadrada; la estantería empieza en y≈870 |
| Menú visible en escritorio; «Menú» con palabra en móvil | ✅ | Cabecera |
| Estantería: 7 baldas, enlace entero, palabra clave primero, dato real | ✅ datos · ⚠️ forma | No se ve que sean enlaces; falta el chevron del esquema móvil |
| Bloque gente: **foto documental del taller con personas**, «en la línea de Cumella y Union»; sin permiso, «foto del taller y la reseña» | ❌ | La foto provisional es un macro de una mano con dos trozos de aglomerado, con flash de compacta sobre negro (1440 y≈1900–2350), bajo un pie que promete «Santiago y Eugenio en el taller». Ni personas ni taller |
| Cierre con «Pide precio» y WhatsApp, sin teléfono | ✅ | 1440 y≈2615–2730 |
| Pie con contacto, horario provisional y CIF | ✅ | Pie |
| JSON-LD `LocalBusiness` **y `WebSite`** [F13] | ⚠️ | Solo `LocalBusiness` |

La sirve con disciplina. Falla en las dos fotos, que son justo lo que la jerarquía describe con más detalle.

---

## Impresión general

Es la portada más ordenada y honesta que ha salido en el proyecto: hace lo que dice la jerarquía, con un sistema
tipográfico que cumple a rajatabla lo de «máximo 3 tamaños» y una ejecución cuidada. **El problema es que es un
esquema muy bien compuesto, no una portada a la altura de las referencias.** El 85 % de la página es letra sobre
crema. La foto, que en Nakagawa, Union y Cumella es la portada entera, aquí es una franja de textura (1440 × 364) y
un macro de compacta. La mayor oportunidad no está en la letra, que ya está bien: está en **dar a la foto el peso
que le da el gusto de Daniel** («fotos grandes, material real, gente») y en romper una vez la monotonía 6/6.

## Lo que funciona

1. **El sistema de tres tamaños con papel fijo** (52 / 20 / 14 en escritorio, 34 / 18 / 14 en móvil) y un solo peso.
   Responde literalmente a «No tiene sentido cada cosa de un tamaño». Wittgenstein es sobria, se lee bien a 14 px y
   el «×» de «2440 × 1220» se ve. No hay palabras de otro color, etiquetas sobre titulares, tarjetas ni pasos.
2. **La estantería como índice del negocio.** Siete líneas, cada una con un dato real y comprobable («23 modelos,
   desde 182 € + IVA, a partir de 5 puertas»). Es lo más útil de la página para quien no conoce MEGA, y en móvil
   (palabra arriba, dato debajo, filete) se lee de un barrido.
3. **Oficio en lo que no se ve:** selección en color chapa, barra de desplazamiento con la paleta, foco visible,
   `prefers-reduced-motion`, icono externo en SVG (no un carácter suelto), textos alternativos descriptivos y enlaces
   de maqueta que avisan en vez de romperse. Contraste medido: tinta 14,4:1, pardo 5,4:1.

## Problemas prioritarios

**[P1] Las fotos no están a la altura del listón ni de la jerarquía.**
- *Por qué importa:* lo que hace buenas a las cuatro referencias es la imagen (luz lenta sobre el material, manos
  trabajando, taller en carrete). La franja del canto ocupa el 40 % de la primera pantalla y, en tonos rosa y verde
  azulado con una raya de tinta turquesa (1440, y≈600), se lee como papel o estratos de roca, no como tablero.
  La foto de la gente es un macro con flash que promete personas que no salen.
- *Arreglo:* ver arreglos 1 y 4. *Comando:* `/impeccable layout`, después `/impeccable polish`.

**[P1] La estantería no parece clicable.**
- *Por qué importa:* es la navegación principal por producto (F1, F6) y en táctil no hay hover: las filas se leen
  como una tabla de precios, el «aspecto de tabla» del suspenso 1 de Daniel.
- *Arreglo:* arreglo 3. *Comando:* `/impeccable clarify`.

**[P1] El enlace de reseñas apunta a otro nombre comercial.**
- *Por qué importa:* la prueba de confianza del bloque 4 lleva a la ficha de «Armarios Madrid Online». Si la nota y la
  reseña son de esa ficha, la portada atribuye a MEGA una prueba de otro perfil, y rompe la coherencia de nombre que
  pide Google [F12].
- *Arreglo:* arreglo 5. *Comando:* `/impeccable harden`.

**[P2] Jerarquía plana y ritmo monótono.**
- *Por qué importa:* seis titulares a 52 px y cuatro bloques seguidos con la misma partición 6/6 y el mismo hueco de
  128 px. Todo pesa igual y la página se lee como diapositivas (la regla de `layout.md`: «un valor de espacio repetido
  hasta que todo pesa igual»). Los dos grupos de la estantería están casi tan separados (96 px) como dos bloques que no
  tienen nada que ver (128 px). La vuelta 7 del diseñador uniformó los bloques a propósito; el precio es este.
- *Arreglo:* arreglos 2, 4 y 6. *Comando:* `/impeccable layout`.

**[P2] La primera pantalla del móvil.**
- *Por qué importa:* dos botones negros «Pide precio» idénticos a 280 px uno del otro (390, y≈27 y y≈306); botones de
  la cabecera de 31 px de alto (por debajo de 44); el nombre dos veces seguidas (cabecera y H1); y una foto cuadrada
  de 390 px que no informa y deja la estantería fuera de la primera pantalla.
- *Arreglo:* arreglos 7, 8, 9 y 10. *Comando:* `/impeccable adapt`.

## Personas

**Jordan, particular de Vallecas que compara almacenes (en primera visita):** en 5 segundos sabe quién, qué y dónde.
Se atasca en «canteado» (no sabe que es ponerle el borde) y en «Cantos de formas y macizo hasta 15 mm». En el móvil
recorre la estantería sin saber que cada fila se abre; llega al pie y usa el teléfono, justo lo que la jerarquía
quería evitar.

**Casey, en el móvil y con prisa:** «Pide precio» de la cabecera y «Menú» miden 31 px de alto y están pegados (8 px
de separación). El botón grande está en la mitad de arriba (y≈306), lejos del pulgar, aunque el cierre lo repite
abajo. La foto cuadrada le cuesta un deslizamiento entero sin darle nada.

**Riley, que prueba los bordes:** pulsa «Leer las reseñas en Google» y aparece otra empresa. El pie de la foto dice
«Santiago y Eugenio en el taller» y la foto es una mano. «4,3 sobre 5, con 54 reseñas» está escrito a mano y
caducará. El WhatsApp sin confirmar ya funciona de verdad.

**Paco, carpintero que repite (perfil de `clientes.md` §2-A):** su bloque está en la tercera pantalla y su acción es un
enlace de texto a 20 px dentro de un párrafo de cinco líneas. Lo encuentra, pero el bloque no tiene más peso que los
otros.

## Observaciones menores

- Cifras tabulares en toda la página (`body { font-variant-numeric: tabular-nums }`): en texto corrido abren huecos
  («1 5 mm», «1 989»). Las tabulares son para columnas que se alinean, y aquí no hay ninguna.
- En el pie de escritorio, «al lado de la M-» / «30.» se parte por el guion (1440, pie, columna 1).
- El velo de 0,4 a 0 en 2,4 s sobre una franja se lee como una imagen que carga tarde, no como luz que llega.
  `craft-floor.md` pide ir más allá de la opacidad: una máscara que barra en una dirección sí parecería luz.
- La ayuda «Una foto o un boceto…» va debajo de WhatsApp, separada del botón al que tranquiliza.
- La cabecera de escritorio (nombre · menú centrado · botón) es la cabecera de cualquier SaaS. No es grave, pero
  Huguet y Cumella demuestran que puede ser letra pura en la retícula.
- Las baldas, con el nombre en las columnas 1–6 y el dato en las 7–12, dejan unos 700 px entre las dos cosas a 1440;
  el filete ayuda a seguir la fila, el ojo no.

## Preguntas para pensar

- Si la foto del canto enmarcara la proporción del tablero (2:1) en vez de una franja de 4:1, ¿se entendería el
  negocio sin leer?
- ¿Qué pasaría si «Quien te atiende…» fuera una foto grande de alguien cortando, a todo el ancho, y la frase su pie?
- ¿Necesita la estantería titulares de cartel, o es un índice que se lee mejor en letra de índice?

---

## Listón frente a las referencias del cliente: **6/10**

| Referencia | Lo que la hace buena | A2 |
|---|---|---|
| Nakagawa | La luz lenta sobre el material ocupa toda la pantalla; el texto es poco y está quieto | Calma y poco texto: sí. El material, a 1440 × 364 y sin luz que se mueva, no manda |
| Union Boulangerie | Vídeo de manos trabajando: oficio y barrio | No sale nadie trabajando |
| Cumella | Taller en fotos de carrete, grandes, con letra mínima | Cumple la letra mínima; la foto de taller es un macro de compacta a 6 columnas |
| Huguet | El material como portada en una retícula fina y visible | La retícula existe, pero solo se ve en los filetes de la estantería; el material no hace de portada |

Está al nivel de las referencias en **contención y composición tipográfica** (Cumella usa una Times de sistema; A2
está mejor compuesta). Está muy por debajo en **imagen**, que es lo que Daniel marcó en las cuatro. Baja un punto
respecto a la primera pantalla de A en la ronda anterior (7/10) porque la foto ha encogido de dos tercios de pantalla
a una franja, y la página completa repite la misma partición cuatro veces. Con una foto propia de una pila de
melamina en Mendívil a ~55 % del alto y una foto de taller con personas a todo el ancho, sube a 8. La letra y el
sistema ya están para un 8.

---

## Arreglos priorizados (qué · dónde · cómo)

1. **[P1] Foto del canto más grande y más limpia** · primera pantalla, `.material .marco` · subir la altura a `clamp(360px, calc(100svh - 440px), 560px)` (≈50 % a 900 de alto) con el espacio que liberan los arreglos 2 y 16, recortar la raya turquesa (1440 y≈600) y llevar el color hacia `--chapa` (menos rosa y verde); la definitiva, una pila de melamina fotografiada en Mendívil.
2. **[P1] Bajar «Lo montas tú» y «Te lo hacemos» de L a M** · `.grupo h2` (y en `jerarquia.md`, tabla de papeles) · ponerlos en `t-m` y tinta sobre el filete de tinta: quedan cuatro titulares L (H1, oficio, gente, cierre), el H1 vuelve a mandar y se ganan ~45 px para la foto.
3. **[P1] Que cada balda parezca un enlace** · `.balda` · añadir una flecha SVG del mismo trazo que el ↗ en la columna 12, alineada a la derecha y en pardo, que se desplace 4 px al pasar el ratón; en ≤760 px, un chevron SVG a la derecha de la fila del nombre (como el esquema móvil de la jerarquía).
4. **[P1] Foto de la gente: taller con personas, a todo el ancho** · bloque `.gente` · cambiar el macro con flash por una foto documental con licencia, con luz natural, de alguien en la sierra o la canteadora (o del taller vacío si no hay, como dice la jerarquía «sin permiso»); ponerla en las 12 columnas a 3:2 con el H2 encima y la reseña en las columnas 7–12 debajo. Rompe la monotonía 6/6 y elimina el hueco de la columna izquierda (1440 y≈2060–2350).
5. **[P1] Arreglar el enlace de reseñas** · `.gente`, `href` de «Leer las reseñas en Google» · sustituir la búsqueda «Armarios Madrid Online…» por la URL de la ficha de MEGA con su `place_id`, y confirmar que la nota 4,3 / 54 y la reseña de Santiago son de esa ficha; si no, quitar la cifra.
6. **[P2] Ritmo: juntar lo que va junto** · `.grupo + .grupo` · de `u*12` (96 px) a `u*6` (48 px), y dejar 128 px solo entre bloques distintos, para que la estantería se lea como una sola pieza.
7. **[P2] Un solo botón negro por pantalla en móvil** · `.cab .acciones .boton` en ≤760 px · pasar el «Pide precio» de la cabecera a `.boton.claro` (contorno), o esconderlo mientras el botón de la entrada esté a la vista (IntersectionObserver).
8. **[P2] Objetivos táctiles de la cabecera** · `.cab .acciones .boton` en ≤760 px · `min-height: 44px` y separación de 12 px entre «Pide precio» y «Menú» (ahora 31 px de alto y 8 px de separación).
9. **[P2] El nombre una sola vez en la portada** · cabecera de la portada · en la home, ocultar a la vista el nombre de la cabecera (se queda para el lector de pantalla) y subir el H1 a la fila de la cabecera, arriba a la izquierda: cumple F1 2.1 sin leer «Maderas Eugenio García» dos veces en 100 px. En las demás páginas, la cabecera sigue igual.
10. **[P2] Foto del móvil a 4:3, no cuadrada** · `.material .marco` en ≤760 px · `aspect-ratio: 4 / 3` (390 × 292): la foto se queda en la primera pantalla y asoma el titular de la estantería a 844 de alto, que es la regla de la jerarquía.
11. **[P2] La ayuda pegada a su botón** · `.entrada .ayuda` · en escritorio, justo debajo de «Pide precio» y con su ancho; en móvil, entre el botón y el enlace de WhatsApp.
12. **[P2] Quitar jerga de la estantería** · balda Mecanizado y Corte y canteado · «Cantos de formas y macizo hasta 15 mm» → «Cantos rectos o en curva, también de madera maciza hasta 15 mm»; añadir «(el borde)» la primera vez que salga «canteado», o decirlo en el dato.
13. **[P3] JSON-LD `WebSite`** · `<head>` · añadir el bloque `WebSite` con `name` y `url`, que pide F13 en la jerarquía.
14. **[P3] Cifras proporcionales en el texto** · `body` · `font-variant-numeric: proportional-nums lining-nums`; tabulares solo donde haya columnas de cifras.
15. **[P3] Que «M-30» no se parta** · pie, columna «Ven al almacén» · guion que no rompe (U+2011) o `white-space: nowrap` en «M-30».
16. **[P3] Pie de foto del canto dentro de la foto** · `.material figcaption` · ponerlo en S sobre la propia foto, abajo a la izquierda, con fondo de tinta al 70 %: sigue el aviso de modo demo y libera una línea de la primera pantalla para el arreglo 1.
17. **[P3] Que el movimiento parezca luz** · `.material .velo` · cambiar el fundido uniforme por una `mask-image` en degradado lineal que barra de izquierda a derecha una sola vez (2,4 s, ease-out exponencial, nada con `prefers-reduced-motion`), o quitarlo.
18. **[P3] Teclado en el menú del móvil** · script del menú · cerrar con Esc y devolver el foco al botón «Menú».

Questions skipped: delegated run
