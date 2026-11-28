# Crítica en frío del boceto «El taller de Mendívil»

⚠️ DEGRADED: single-context (subagente delegado en solo lectura; prohibido ejecutar scripts y binarios de las skills, así que no ha corrido `impeccable detect` ni ningún comprobador de taste)

Crítico independiente · 28-11-2026 · No he hecho este diseño.
Material revisado: `scratchpad/oficina/director-arte/boceto/` (index.html, encimeras.html, site.css, tokens.css, img/)
y las 14 capturas de `../capturas/`. La justificación (`diseno/direccion.md`) la leí **después** de mirar.
Skills aplicadas (leídas, no ejecutadas): impeccable (SKILL, critique, critique-rubric, craft-floor, new-work,
new-work-world, mode-persuade), taste-skill 2.5.1 (SKILL, copy-tells, layout-v4, sections §4 Place y página corta,
photos, moments, CHANGELOG para los diales), frontend-design.

Cómo citar las capturas: `index-1440 y≈N` es la altura en píxeles reales de la captura de página entera.

---

## 1. Veredicto en tres líneas

1. Es una **plantilla de landing de negocio local** (titular + entradilla + botones, rejilla de 6 preguntas, banda con
   precios, dos columnas de servicios, pasos 1-2-3, «quiénes somos» con testimonio, pie oscuro con CTA y 4 columnas)
   pintada con un **verde menta de clínica y un verde botella de farmacia**, y en todo el sitio no hay madera.
2. La letra empeora el disfraz: una **slab muy gruesa a 76-88 px** que grita en cada sección, con un teléfono más grande
   que el titular, y un texto en Atkinson cuyo **cero con punto** (24Ø0, 1Ø mm, 2Ø21) da aire de terminal: justo lo
   «técnico» que Daniel ya suspendió con un 1/10.
3. Y se enseña **sin terminar**: 25 etiquetas rojas «por confirmar», 3 cajas rayadas de «Foto pendiente», un tablero
   dibujado que es un rectángulo blanco vacío, una foto de 800 px estirada a 1216 y otra con marca de agua. El ojo de
   Daniel ve rojo de error, huecos y verde de ambulatorio: por eso le parece horrenda.

---

## 2. Crítica impeccable completa

**Método:** degradado, una sola mente (ver banner). Assessment B (detector) no se ha ejecutado: sustituido por
inspección manual de las capturas y del CSS. Superficie: portada = modo **Persuade**; encimeras = Persuade con un
formulario **Operate** dentro.

### 2.1 Veredicto de especificidad (lo primero)

**Intercambiable con cualquier categoría.** Cambia «tablero» por «empastes» y el nombre, y la portada sirve tal cual a
una clínica dental de barrio, a una gestoría o a un fontanero: la paleta menta + verde botella + blanco es la de las
farmacias, los centros de salud y las eléctricas «verdes». La estructura es la secuencia por defecto de cualquier
generador de landings. Lo único que solo podría ser de MEGA es **la cota de lápiz y el plano de la encimera del
formulario** (`encimeras-1440-estado-formulario-L.png`, `encimeras-1440-estado-error.png`). Está enterrado a 3.700 px de
la cabecera de encimeras y no aparece en la portada salvo como el rectángulo vacío de la melamina.

`impeccable/reference/new-work-world.md` paso 1 avisa: la lectura literal de la metáfora del encargo cuenta como el
surco y como mucho gasta un candidato. «La web es el taller» → «pintar la web del color de la pared del taller» es esa
lectura literal. Y la pared que se ha muestreado es la parte **más fea** de `taller.jpg`: un verde institucional bajo
fluorescentes (`index-1440 y≈780-1100`). El dossier tampoco cumple el paso 5 («Una sola dirección»): sin
alternativas, sin la opción estándar y sin tirada (`concept-seed`), así que no ha habido nada contra lo que medirla.

### 2.2 Puntuación de la rúbrica (Nielsen, 0-4)

| # | Heurística | Nota | Evidencia (captura y zona) |
|---|---|---|---|
| 1 | Visibilidad del estado | 3 | Bien: la pestaña activa en «Encimeras» (`encimeras-1440-pantalla1`, nav), las fichas elegidas con borde y ✓, la cota que se pone roja al escribir (`encimeras-1440-estado-formulario-L`). Falta: «Enviando…» y «Recibido» no están diseñados (lo admite §9 del dossier). |
| 2 | Lenguaje del mundo real | 2 | Bien: «Mide cada tramo por el lado de la pared», «Aún no lo sé». Mal: «por confirmar» es lenguaje interno que ve el cliente (13 veces en `index-1440`, 12 en encimeras). Jerga sin traducir para el vecino: «canteáis», «mecanizado», «HPL de Abet Laminati», «alistonado», «hidrófugo» (`index-1440 y≈200-400`, `encimeras-1440 y≈1500-2000`). |
| 3 | Control y libertad | 3 | Bien: todo opcional, «Aconsejadme», «No lo sé», «Aún no lo sé», «Copia el texto» si WhatsApp no abre (`encimeras-1440 y≈4600-5100`). |
| 4 | Coherencia y estándares | 2 | El rojo significa tres cosas (cota, dato dudoso, error: `encimeras-1440-estado-error` frente a cualquier chip). El subrayado significa enlace en los h3 de «¿Para dónde es?» (`encimeras-1440 y≈2700`) y «dato dudoso» en el texto. El CTA cambia de nombre 4 veces: «Pide precio», «Pide precio desde la web», «Pide precio de tu encimera», «Enviar por la web». El teléfono tiene 3 tamaños. h3 «Madera maciza» = h2 «Elige el material» (`encimeras-1440 y≈1050-1200`). |
| 5 | Prevención de errores | 3 | Teclado numérico, «cm» dentro del campo, formas con dibujo. Pero el placeholder «240» en gris se lee como valor ya escrito: en `encimeras-1440-estado-error` el campo enseña «240 cm» y a la vez el error pide «Pon el largo». |
| 6 | Reconocer antes que recordar | 3 | Formas con pictograma (Recta, En L, En U, Con isla), opciones visibles, sin desplegables. |
| 7 | Flexibilidad y eficiencia | 3 | Llamar, WhatsApp o formulario; «Soy profesional»; mandar un despiece en Excel, PDF o foto (`index-1440 y≈1950`). |
| 8 | Estética y minimalismo | **1** | El fallo central. 25 chips rojos, 3 huecos rayados, un dibujo vacío, el teléfono dos veces a 88 px en la misma página, zonas muertas (arriba a la derecha del hero `index-1440-pantalla1`, unos 600×350 px de menta vacía; columna izquierda vacía unos 1.500 px junto al formulario `encimeras-1440 y≈3300-4800`; media pantalla vacía a la derecha del acordeón `encimeras-1440 y≈5200-6000`). Todo lleva el mismo peso de slab gruesa. |
| 9 | Recuperarse de errores | 3 | Mensaje en positivo y con la salida («o añade una foto»). Pero aparece unos 150 px por debajo del campo, debajo del dibujo, no junto al campo (`encimeras-1440-estado-error`). |
| 10 | Ayuda y documentación | 3 | Preguntas frecuentes y un consejo de oficio bajo cada pregunta del formulario. |
| **Total** | | **26/40** | **Aceptable** (20-27): hacen falta mejoras serias antes de que el usuario quede contento. |

Lectura de la nota: la UX aguanta (el recorrido para pedir precio está pensado), **lo que suspende es la heurística 8 y
la especificidad**. Es decir: la queja de Daniel es visual y es justa.

### 2.3 Carga cognitiva (lista de 8)

Fallan 4: **foco único** (en la primera pantalla compiten el h1 de 76 px y el teléfono de 88 px, más dos botones, dos
bloques con icono y un chip rojo), **jerarquía visual** (teléfono > h1; h3 = h2 en encimeras), **pocas opciones**
(menú de 6 enlaces + botón = 7; «¿Para dónde es?» en 5 columnas), **revelado progresivo** (encimeras pregunta
«¿Para dónde es?» dos veces, en la sección `y≈2600` y otra vez en el formulario `y≈3350`). → **Carga alta (4+).**

### 2.4 Viaje emocional (pico y final)

- El **pico** prometido es «Somos dos, y nos vas a conocer» (`index-1440 y≈4800-5300`): justo ahí se ven dos cajas
  vacías de «Foto pendiente». La sección de las personas no tiene personas. Es el peor valle de la página.
- El **final** es un pie verde botella que repite el hero (teléfono gigante + WhatsApp) y una lista de enlaces con CIF.
  Ni gente ni un sitio que se pueda imaginar.
- Lo único que da gusto es el formulario de encimera cuando la cota se pone roja. Pasa a 3.700 px de la cabecera.

### 2.5 Problemas prioritarios

**[P0 para la propuesta] Un mundo visual de ambulatorio, sin madera**
- Qué: menta `#DCE9E0` arriba, verde botella `#1E3B30` abajo y blanco en medio, en todas las páginas. El color de
  madera (`--canto #C99E6B`) está prohibido fuera de los dibujos (tokens.css) y ocupa 3 barritas de 10-19 px
  (`index-1440 y≈1600-1850`).
- Por qué importa: un almacén de tablero cuya web no tiene ni un campo de madera, melamina o canto se lee como
  servicio sanitario o institucional. Es lo primero que ve Daniel y lo que decide el «horrenda».
- Arreglo: cambiar de mundo (ver §4), no retocar tonos. Que el color lo pongan las muestras reales de su género.
- Comando: `/impeccable shape` → new-work-world con tirada real.

**[P1] Un esqueleto de plantilla, sección por sección**
- Qué: las 8 secciones de la portada son los bloques estándar (§3, huellas 1-12). Todas siguen el mismo patrón:
  h2 a la izquierda, entradilla gris y contenido en rejilla en un contenedor de 1216 px, alternando menta y blanco.
- Por qué: la intercambiabilidad viene del esqueleto, no de la piel; repintarlo no lo arregla
  (`mode-persuade.md`: «el titular sobre entradilla y botón, y la fila de tarjetas iguales, es la plantilla la pinte
  el mundo que la pinte»).
- Arreglo: portada corta de 3-4 pantallas (taste, página corta: hay menos de 8 fotos utilizables) con una composición
  que salga del mundo elegido.
- Comando: `/impeccable layout`, `/impeccable distill`.

**[P1] Se enseña la obra a medio hacer como si fuera el diseño**
- Qué: 25 etiquetas rojas con subrayado discontinuo, 3 cajas rayadas «Foto pendiente», el tablero dibujado vacío
  (`index-1440 y≈1550-1900`).
- Por qué: el rojo es el color más fuerte de la página y está en error. El cliente juzga lo que ve, no la leyenda.
- Arreglo: los datos dudosos van a una hoja aparte para el negocio. En el boceto se escribe un valor verosímil o se
  quita el bloque. Ningún hueco de foto: o hay foto o la sección no existe.
- Comando: `/impeccable distill`, `/impeccable polish`.

**[P1] Las pocas fotos, maltratadas**
- Qué: `taller.jpg` (800×242) estirada a 1216 px y cortada por el pliegue: en la primera pantalla solo se ven vigas y
  fluorescentes (`index-1440-pantalla1`, franja inferior). `abuhardillado.jpg` con la marca de agua «megasl.com» en
  mosaico, a 588 px de ancho (`index-1440 y≈2070-2400`). La de laminado, oscura y blanda (`encimeras-1440 y≈1500`). La
  página de **encimeras no enseña ni una encimera**: su hero es `corte.jpg`, cantos de tableros apilados, la misma
  foto que en la portada. Esquinas redondeadas de 6 px en todas las fotos.
- Por qué: una foto blanda o con marca de agua parece robada de un catálogo, y quita la confianza que la foto real
  debía dar.
- Arreglo: no ampliar nunca. Cada foto a su tamaño real o menos, en marcos pensados para ese tamaño. Las de marca de
  agua, fuera hasta tener el original. Esquinas rectas.
- Comando: `/impeccable layout`.

**[P2] Jerarquía tipográfica rota y una letra de texto con aire técnico**
- Qué: teléfono 88 px > h1 76 px; h3 de materiales a 52 px igual que el h2; Hepta Slab a peso 720-820 en todos los
  titulares: sin contraste de peso, todo grita. El 0 con punto de Atkinson en «24Ø cm», «62», «2Ø21», «1Ø mm» y en
  las cotas del dibujo.
- Comando: `/impeccable typeset`.

### 2.6 Personas

- **Jordan, vecino que llega por primera vez (móvil o PC):** quiere saber «¿me cortáis un tablero y cuánto cuesta?».
  En la primera pantalla de 390 (`index-390-pantalla1`) lee un titular de 4 líneas, una entradilla de 5 líneas, un
  teléfono enorme, 2 botones apilados y un chip rojo. No hay ni una imagen de madera o del taller. Ve «por confirmar»
  junto al horario y deduce que no sabe si estará abierto. Llamará o se irá.
- **Casey, con el móvil en la mano en el almacén de al lado:** la barra fija «Pide precio / Llamar» está bien
  (`encimeras-390-pantalla1`). Pero la portada mide 8.895 px a 390, unas 10,5 pantallas, para un negocio de dos
  personas, y lo que alarga es texto, el dibujo vacío y huecos.
- **Riley, el que lo prueba todo:** deja vacío el tramo 1 y el campo sigue enseñando «240» en gris mientras el error
  dice «Pon el largo». Pide precio de una encimera y no ve ninguna foto de encimera hecha por MEGA.
- **Paco, carpintero de 60 años (perfil del propio dossier, §3):** busca los gruesos y los precios del tablero. Los
  encuentra en la banda de la melamina, bien. Pero los precios llevan «por confirmar» y el compacto dice «en stock
  [por confirmar]». Para un profesional, un precio con asterisco rojo no es un precio.

### 2.7 Observaciones menores

- «Desde 1989» aparece 4 veces en la portada (taste copy-tells [copy-since]: una vez).
- La cabecera dice «MEGA, almacén y taller en Vallecas» justo encima de un h1 que dice lo mismo.
- WhatsApp: el icono en la cabecera, el botón en el hero, el botón en los pasos, el botón en el pie y la barra móvil.
  Son 5 llamadas a la misma acción (taste [action-repeat]).
- El acordeón solo abre la primera pregunta y deja el 40 % derecho de la banda vacío.
- La cita de la reseña va en serif ligera a tamaño de h2: el «pull quote» de plantilla, y además con «permiso para
  publicarla [por confirmar]».
- Iconos de trazo Lucide junto a la dirección y el horario: el kit por defecto.

### 2.8 Preguntas para pensar

- ¿Qué pasaría si la portada cupiera en 3 pantallas y enseñara género real en la primera?
- Si el formulario de encimera es lo único propio, ¿por qué no es el centro de la portada?
- ¿Cómo sería esto si la madera y la melamina pusieran el 50 % del color?

Questions skipped: delegated run.

---

## 3. Huellas de plantilla o de IA, con la regla que las prohíbe

| # | Huella | Dónde | Regla que la prohíbe |
|---|---|---|---|
| 1 | El mismo patrón en todas las secciones: h2 a la izquierda + entradilla gris debajo + rejilla. Ojo: aquí los titulares **no** van centrados, pero repetir el mismo bloque es la misma huella. | 7 secciones de `index-1440`, 5 de `encimeras-1440` | taste `copy-tells.md`, «The section template» y «Perfect evenness» [copy-rhythm]; taste v2 (CHANGELOG) «Section-Layout-Repetition Ban» |
| 2 | Rejilla 3×2 de preguntas iguales (titular + texto + enlace subrayado) | `index-1440 y≈180-450` y `y≈1050-1300` | impeccable `craft-floor.md` Refuse: «Same-size cards of icon plus heading plus text as the page structure» (aquí sin borde, el mismo esqueleto); `critique-rubric` chunking |
| 3 | Pasos numerados 1-2-3 «Cómo te damos precio» en una banda tintada con dos botones; el paso 3 (recoger) no es un paso para dar precio | `index-1440 y≈3900-4500`, `index-390-3` | taste `copy-tells.md` «step numbers on parallel features» [copy-numbered]; `craft-floor.md` «Section numbers unless the sequence itself carries information»; frontend-design «numbered markers… only if the content actually is a sequence» |
| 4 | Caja redondeada tintada (radio 12) como contenedor de la oferta de melamina | `index-1440 y≈1520-1990` | taste `layout-v4.md` §2: «no inset coloured box standing in for a ground»; `craft-floor.md` «soft-shadowed rounded rectangles standing in for content» |
| 5 | Ilustración vectorial en lugar de foto: un rectángulo blanco con cotas | misma banda, a la derecha | taste `sections.md` §4 página corta: «No mood stock, code ground, drawing, empty box or note»; taste SKILL §2 «never a drawing» |
| 6 | Cajas «Foto pendiente» con rayado e icono de cámara | `index-1440 y≈4850-5150` (×2), `encimeras-1440 y≈1090-1360` | taste house rule 2 «Every visual renders, never an empty ground»; checklist [placeholder, sample-label] |
| 7 | Etiquetas rojas «por confirmar» + subrayado discontinuo rojo (25 en total) | todas las capturas, también en el hero | taste checklist [placeholder, sample-label]; frontend-design «unnecessary typographic labels»; rúbrica, persona Sam: «meaning conveyed by color alone (red = error)» |
| 8 | Hero de plantilla: titular + entradilla + botones a la izquierda, ficha con iconos a la derecha, foto debajo cortada por el pliegue | `index-1440-pantalla1` | `mode-persuade.md` «a headline over subcopy and a button… is the template whatever world paints it»; taste `layout-v4.md` §3 «never a first screen that ends on a visual cut by the fold»; frontend-design «Open with the most characteristic thing in the subject's world» |
| 9 | El número gigante como héroe (teléfono a 88 px), repetido en el pie | `index-1440-pantalla1`, `index-1440 y≈5600` | `craft-floor.md` «The hero-metric template: big number, small label»; frontend-design «a big number with a small label… is the default treatment» |
| 10 | Pie de plantilla: banda oscura con CTA final repetido + 4 columnas de enlaces + fila legal | final de las dos páginas | taste `sections.md` §4 «Get directions is never repeated» y [action-repeat]; el pie repite el hero en lugar de cerrar |
| 11 | Acordeón de preguntas frecuentes sobre banda tintada | `encimeras-1440 y≈5100-6000` | taste `sections.md` §4 Place: «Never on a place: … tabs, accordions» |
| 12 | Cinco columnas iguales con h3 subrayado («¿Para dónde es?»), duplicadas en el formulario | `encimeras-1440 y≈2650-2950` | `craft-floor.md` same-size cards; rúbrica, «Minimal choices ≤4» |
| 13 | Fotos con esquinas redondeadas de 6 px y filete | todas | taste `sections.md` §4 Place: «a rounded or filtered photograph» nunca; «square corners» |
| 14 | Foto ampliada (800 px → 1216 px; en retina, ×3) | `index-1440-pantalla1` | taste [photo-upscale]; y la regla del propio dossier (§6.1, ×1,5 como máximo), que se incumple en pantallas de alta densidad |
| 15 | Foto con marca de agua en mosaico, enseñada grande | `index-1440 y≈2070-2400` | taste house rule 6 «More and better real photographs»; `megasl/CLAUDE.md` «Fotos reales del negocio» (una marca de agua parece de banco) |
| 16 | Iconos de trazo de kit (Lucide) para dirección y horario | hero y pie | taste SKILL §3, fila «Real tool, app and file icons»: «-» en *place*; regla 7, iconos reales y nunca dibujados |
| 17 | Cita grande de testimonio con atribución | `index-1440 y≈5150-5550` | taste `copy-tells.md` «Polished testimonials»: solo si el negocio la da palabra por palabra, y aquí va «[por confirmar]» |
| 18 | «Desde 1989» ×4 y «Santiago y Eugenio… desde 1989» con los nombres sin confirmar | portada | taste `copy-tells.md` [copy-since] y «The origin template» / «Invented specifics» |
| 19 | Voz de la casa: cálida, modesta y con frase redonda al final («Te contesta quien lo va a cortar», «Somos dos, y nos vas a conocer») | portada | taste `copy-tells.md` «The house voice» y «The dry closer» |
| 20 | Cero con punto en medidas y precios del texto: código disfrazado | `encimeras-1440-estado-error` «24Ø», cotas «244Ø» | `craft-floor.md` «Monospace as a costume for "technical"» (mismo efecto); frontend-design «Choose your typefaces deliberately» |
| 21 | Bandas alternas menta/blanco como único ritmo | las dos páginas | `craft-floor.md` «Light or dark picked by category»; taste `layout-v4.md` (una banda de color por página como mucho en *place*) |
| 22 | Página larguísima con menos de 8 fotos utilizables (6.631 px a 1440 ≈ 7,4 pantallas; 8.895 px a 390) | `index-1440.png` entera | taste `sections.md` §4 «The short page (under 8 photographs): three screens, 2,700px at most» |

**Diales de taste** (son de taste v1/v2, ver CHANGELOG; la 2.5 los sustituye por repartos con scripts). Lectura del
boceto: DESIGN_VARIANCE **3** (simétrico, todo en el mismo contenedor, alternancia previsible), MOTION_INTENSITY **2**
(cota y hover), VISUAL_DENSITY **4** (mucho aire sin contenido: huecos y zonas muertas). Objetivo para MEGA:
VARIANCE **6-7** (una composición que salga del género, no de la rejilla), MOTION **3** (un solo momento con
sentido), DENSITY **6** (un almacén es denso: género, medidas, precios a la vista). Tipo de negocio según taste:
**place** (la gente va a la puerta); con menos de 8 fotos utilizables, **página corta**.

---

## 4. Qué haría falta para que fuera de primer nivel

Aviso: `new-work-world` exige que la dirección salga de una tirada (`concept-seed`) y que se presente con rivales. No
he podido ejecutarla. Lo que sigue es mi candidata con base sólida, para meterla en esa tirada, no para saltársela.

### 4.1 Pasos 1-2 de new-work-world, resumidos

- **Lo que hace a MEGA única:** convierte un tablero de 2440 × 1220 en las piezas exactas de tu mueble (cortado,
  canteado, taladrado), y un taller cercano lo termina.
- **Escena real:** el vecino con el móvil y una foto del hueco; el carpintero que manda un despiece en Excel; el
  mostrador con muestrarios.
- **El surco:** (a) la web «de barrio» en verde y slab, que es este boceto; (b) su contrario, la web industrial negra
  y condensada del 1/10; (c) la artesana crema con serif y terracota.
- **Siete candidatos del mundo del cliente, en tres o más familias:** 1) **el despiece o plano de corte** que imprime
  la seccionadora: rectángulos numerados sobre un tablero de 2440 × 1220, con medidas y el retal rayado (papel y
  gráfico); 2) el muestrario de melaminas y cantos del mostrador (material); 3) la pila de tableros vista por los
  cantos (material, `corte.jpg`); 4) el rótulo y el logo actuales de MEGA con la sierra (señalética); 5) el albarán y
  la hoja de pedido a lápiz (papel); 6) el metro plegable amarillo (herramienta: como mucho uno); 7) la señalética del
  Metro de Puente de Vallecas, línea 1 (señalética; peligro de postal).

### 4.2 La dirección: «El despiece»

**La web es un plano de corte.** Cada pantalla es un tablero de 2440 × 1220 (proporción 2:1) dividido en piezas, como
lo imprime la optimizadora de la seccionadora. Las piezas son el contenido: titular, teléfono, foto, precio, enlaces.
Cada pieza lleva su medida en el borde y un canto de color cuando es enlace. El retal (lo que sobra) va rayado:
es el único adorno y además dice la verdad, porque lo que sobra se ve.

- **Por qué sirve al negocio:** es el producto mismo, no una metáfora. Todo carpintero ha recibido un despiece; el
  vecino lo entiende a la primera porque son rectángulos con medidas. Y une portada y formulario en un solo lenguaje.
- **Mejora que se toma de otro candidato (el muestrario):** el color de las piezas no es un tono inventado. Son
  **escaneos reales de las muestras de melamina y compacto de MEGA** (roble, haya, nogal, grafito, blanco, los 16
  compactos), puestos como campos completos. El color lo pone su género (principio 4 de `referencias-diseno.md`,
  deVOL).
- **Mejora tomada del rótulo:** si el negocio conserva el logo de la sierra, se redibuja y se usa una sola vez, en la
  cabecera. Nada de verde en la interfaz.

**Color** (estrategia *Full palette* de impeccable, con 3-4 papeles): fondo blanco melamina `#FAFAF7` (blanco, no
crema); tinta grafito; campos de madera y decorado **como imagen escaneada**, no como color plano; un único color de
acción sacado de su muestrario real (el compacto «Azul ducados», unos `#0E62A8`) para botones y enlaces; el rojo lápiz
**solo** en cotas. El rojo deja de significar «error» y «dudoso»; el error se marca con icono, texto y borde de
acción.

**Tipografía** (una familia, dos anchos; frontend-design: «una familia o dos, y si son dos, claramente
distintas»): **Archivo** (Omnibus-Type, SIL OFL, variable de ancho 62-125 y peso 100-900). Titulares en **ancho
expandido (≈115-125) y peso 700**, como el rótulo pintado de un almacén de los ochenta: ancho, no condensado (Daniel
rechazó lo condensado). Texto en ancho normal, peso 400, 18 px. Medidas y precios en cifras tabulares de la misma
familia: sin cero con punto y sin monoespaciada disfrazada. Escala con saltos claros: h1 ≤ 72 px, el teléfono
**más pequeño que el h1** (≈40 px), h3 en peso 600 a 24 px. Se retiran Hepta Slab y Atkinson.

**Composición de la portada (corta, 3-4 pantallas, regla de taste para menos de 8 fotos):**
- **Pantalla 1, el tablero.** Un rectángulo 2:1 a todo el ancho del contenedor, partido en 5-6 piezas con sus
  medidas en el borde. La pieza grande lleva el h1 («Te cortamos el tablero a tu medida en Puente de Vallecas»), la
  línea de oferta y la acción en su forma real: **«Mándanos tus medidas»**, que abre WhatsApp o una subida de foto y
  despiece en la misma pieza (`mode-persuade.md`: la acción que vino a hacer el visitante, en su forma de trabajo).
  Una pieza alargada lleva `taller.jpg` **a su tamaño real** (800 px de ancho como mucho; su proporción 3,3:1 encaja
  como pieza de despiece). Otra pieza lleva el precio de la melamina blanca (29,99 € / 34,99 € / 39,99 €, si se
  confirma). Las piezas pequeñas, cada una con su canto de color, son el menú: Corte, Encimeras, Puertas,
  Cubrerradiadores, Visítanos. El retal rayado rellena lo que sobra.
  En el móvil (390): el tablero gira a vertical (1220 × 2440) y las piezas se apilan en el orden de corte.
- **Pantalla 2, el mostrador.** Las dudas reales en texto corrido a dos columnas desiguales, sin rejilla de 6
  casillas, con las medidas y los precios en línea. Al lado, la pila de cantos (`corte.jpg`, que da 1080 px: la única
  que aguanta grande).
- **Pantalla 3, visítanos y pie en uno.** Dirección grande como el momento tipográfico (taste: «address» en grande),
  horario, metro, teléfono, y la exposición (`exposicion.jpg` a 444 px como mucho).
- «Somos dos» **no existe** hasta que haya fotos de Santiago y Eugenio. Mejor ninguna sección que una sección con
  huecos.

**Fotos con la limitación real (pocas, pequeñas, con marca de agua):**
- Regla dura: **ninguna foto por encima de su tamaño nativo en píxeles CSS** (en retina se verá algo blanda, pero
  nunca estirada). El despiece lo permite, porque **las piezas se dimensionan a la foto y no al revés**.
- Las de marca de agua quedan fuera de la portada hasta tener los originales. Como mucho, en «Trabajos hechos», a
  ≤ 400 px, donde la marca molesta menos.
- Lo que más imagen da por menos trabajo: **escanear o fotografiar de frente 10-12 muestras de melamina y compacto**
  del mostrador, con luz de día y el móvil. Son planas, fáciles de hacer bien y dan alta resolución de verdad. Eso
  llena de material real los campos de color.
- La sesión de fotos del §6.3 del dossier sigue siendo la prioridad 1 (personas, fachada, taller en alta, encimeras
  instaladas). Con 8 o más fotos buenas, la portada crece a página compacta.

**El momento memorable (uno solo):** **«Tu despiece».** En la página de encimeras (y luego en corte), lo que escribes
en el formulario se convierte en tiempo real en el plano de corte de tu pedido: las piezas se colocan sobre un
tablero de 2440 × 1220 o sobre el compacto de 3050 × 1300, con el canto marcado en su borde, la junta si el largo
supera el tablero y el retal rayado. Al enviar por WhatsApp va **esa imagen** con las medidas. Es útil (el taller la
recibe ya entendida), es solo de MEGA y desarrolla la cota roja, la mejor idea del boceto actual. Movimiento: las
piezas se asientan con un ease-out exponencial de unos 400 ms al cambiar una medida; con «reducir movimiento», se
dibujan directamente en su sitio.

**Riesgo honesto:** puede quedar frío y técnico si el despiece se dibuja como software (líneas finas, gris, letra de
máquina). El antídoto es que las piezas sean **madera y melamina escaneadas a todo color** y que la tipografía sea de
rótulo ancho. El segundo riesgo es pasarse con la metáfora: el despiece estructura la pantalla 1 y el formulario, y el
resto de la web va en el mismo material sin repetir el juego en cada sección (regla de profundidad de
`mode-persuade.md`).

---

## 5. Qué se conserva del trabajo actual

- **El formulario de encimera** entero en su lógica: preguntas en tono de mostrador, fichas en lugar de desplegables,
  formas con pictograma, el plano con pared rayada y los campos sobre su cota, «Aconsejadme», «Aún no lo sé», todo
  opcional, enviar por WhatsApp con el texto ya escrito y «Copia el texto» por si no abre. Es la base de «Tu despiece».
- **La cota de lápiz roja** como único lenguaje gráfico de medida (sin el uso para «dudoso» y «error»).
- **El contenido estratégico:** las dudas reales del mostrador con números de verdad (corte gratis a escuadra, canto
  hasta 15 mm, precio de la melamina, los gruesos), y la división **«Lo montas tú / Te lo hacemos»**, la mejor idea de
  arquitectura de la portada.
- **La auditoría de fotos (§6.2) y la lista de fotos pendientes (§6.3)** del dossier: correctas y por orden de impacto.
- **El suelo de calidad:** botones y campos de 48 px, foco visible, contraste AA, sin desbordamiento a 390, barra fija
  «Pide precio / Llamar» en el móvil, sin mayúsculas sostenidas, sin etiquetas sobre titulares, sin «→».
- **El blanco melamina** como fondo de lectura (blanco y no crema) y los **16 colores del compacto** como muestrario:
  es el único momento de color con sentido del boceto (`encimeras-1440 y≈1940-2100`).
- Alguna frase con voz propia que se puede quedar si el negocio la firma: «Mándanos tu despiece en Excel, en PDF o en
  una foto», «Un boceto a mano vale».

Se retira: el verde menta y el verde botella como campos de página, Hepta Slab y Atkinson, las bandas alternas, la
rejilla de preguntas, los pasos 1-2-3, la caja de la melamina con el dibujo vacío, las cajas de foto pendiente, los
chips rojos, el pie que repite el hero y las esquinas redondeadas de las fotos.
