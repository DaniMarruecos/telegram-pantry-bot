# Crítica en frío del «salto»: tres primeras pantallas de portada

Crítico independiente · 28-11-2026 · No he diseñado ninguna de las tres.

> DEGRADED: una sola mente y solo lectura. No he ejecutado scripts de las skills (ni `impeccable detect`, ni
> `copy-lint`, ni `slop-lint`). Lo mecánico lo he revisado mirando las capturas y leyendo el CSS.

**Método.** Primero leí la calibración (`diseno/gusto-daniel.md`, `oficina/encargo-salto.md`). Luego miré las cuatro
referencias que le gustan a Daniel (Huguet, Union Boulangerie, Nakagawa, Cumella) y las capturas a 1440 y a 390 de A, B
y C, y después el `index.html`. Las `nota.md` las leí **al final**. Los datos los he cotejado con `negocio.md`.
Rúbrica: Nielsen de 0 a 4 y carga cognitiva (`critique-rubric.md`), `craft-floor.md` y las huellas de
`copy-tells.md`. Personas: Jordan (un particular de Vallecas que quiere cuatro baldas cortadas), Casey (móvil, con
prisa) y Riley (prueba los bordes).

Sobre las notas: en una sola primera pantalla las heurísticas 9 (errores) y 10 (ayuda) casi no se ponen a prueba.
Les doy un 2 neutro a las tres para que la comparación sea justa. La nota de la rúbrica mide **usabilidad**. El
**listón de Daniel** (calma, material real, poco texto, una letra con carácter, salto respecto a hace un año) lo
puntúo aparte sobre 10, porque es lo que decide.

---

## Lo que comparten las tres (y es un problema de la ronda, no de cada una)

- **Las tres usan el mismo mundo de color**: blanco «de melamina» (#F3–F7), tinta parda casi negra y selección de color
  chapa o viruta. A y B tienen además el **mismo esqueleto**: nombre grande arriba, una franja de datos y la foto a sangre
  debajo. En la práctica son dos direcciones (A/B y C), no tres. Es la regla del suspenso 3: cada opción tiene que tener
  su propia tesis.
- **No sale ni una persona trabajando.** Las dos referencias que más pesan en el gusto de Daniel (Union: manos en el
  horno; Cumella: taller en fotos de carrete) van de gente y oficio, y `CLAUDE.md` lo pide («oficio y gente detrás»).
  Las tres enseñan cosas, no a quien las hace.
- **Ninguna lleva una foto del material que vende MEGA.** A enseña chapa de contrachapado de una fábrica de Borneo, B un
  taller de torneado y C aglomerado crudo. La melamina, el producto estrella, no aparece en ninguna.
- Lo bueno: ninguna tiene las huellas prohibidas del encargo (palabra de otro color, etiqueta sobre el titular,
  tarjetas, rejilla de 3, pasos, degradados, emojis). Las tres respetan `prefers-reduced-motion`, tienen un solo
  movimiento, tema propio para la selección y el foco, y teléfono y dirección visibles sin buscar.

---

## A · «El material»

**Lo que se ve.** Arriba, sobre blanco frío, «Maderas / Eugenio García» en una serif tranquila a 96 px. A la derecha,
una frase, la dirección y el teléfono. Debajo, a sangre y ocupando dos tercios de la pantalla, una pila de chapas vista
de canto. En móvil, el nombre en dos líneas, la frase, los datos y la foto hasta abajo. No hay menú.

### Nota de la rúbrica: 25/40 · carga cognitiva: baja (0 fallos) · listón de Daniel: 7/10

| # | Heurística | Nota | Evidencia |
|---|---|---|---|
| 1 | Estado del sistema | 2 | Los enlaces engordan al pasar el ratón y el foco es visible, pero no hay menú ni ubicación: no hay estado que enseñar. |
| 2 | Lenguaje del mundo real | 3 | «a la medida que traigas» es como habla el mostrador. La frase empieza por «2440 × 1220», que es cifra de profesional: el vecino no sabe qué es. |
| 3 | Control y libertad | 2 | Sin menú, desde la portada solo se puede llamar o abrir el mapa. No hay camino a ningún producto. |
| 4 | Coherencia | 4 | Una sola familia, un estilo de enlace y una escala clara: 96 / 26 / 21 / 16 px. |
| 5 | Prevención de errores | 3 | El teléfono es un `tel:` y la dirección abre Maps. No hay dato dudoso a la vista (no enseña horario). |
| 6 | Reconocer antes que recordar | 2 | No se ve qué vende aparte del tablero: encimeras, puertas y cubrerradiadores no salen. |
| 7 | Flexibilidad | 2 | Solo dos salidas, el teléfono y el mapa. |
| 8 | Estética y mínimo | 4 | Es la más limpia: cinco piezas y mucho aire, y la foto manda (1440, y≈355–1250). Le quita un punto la foto (ver fallos), no la composición: se queda en 4 por oficio. |
| 9 | Errores | 2 | Neutro. |
| 10 | Ayuda | 1 | No hay horario ni ningún otro dato aparte de dónde está y el teléfono. |

### Huellas de IA o de plantilla que quedan
- **El «hero editorial» de 2025:** nombre arriba a la izquierda, datos arriba a la derecha y una franja de foto a sangre.
  Es el esqueleto por defecto de las páginas de oficio «premium» que genera un modelo. Aquí está bien ejecutado, pero
  es un esqueleto conocido.
- **Blanco cálido + serif + tinta parda:** roza el cliché de crema + serif. Se salva porque el blanco es frío
  (#F3F3F0) y no hay terracota.
- En el texto, nada: una sola frase, «desde 1989» una vez y ninguna palabra de la lista negra.

### Prueba de la fontanería: **pasa, justo**
Pasa por la frase («tablero… cortado y canteado») y por la idea: el canto es literalmente el servicio de cantear. **No
pasa por la composición**: pon «Fontanería X, desde 1989» y una foto de tubos de cobre apilados, y la maqueta sirve
igual. Todo el peso específico lo carga la foto, y la foto de ahora no es de MEGA.

### Fallos y arreglos
1. La foto es chapa cruda de una fábrica de contrachapado de Borneo, con astillas, tierra y dos gatos hidráulicos en las esquinas (1440, y≈1080–1250). Arreglo: buscar un canto de melamina o MDF apilado o, mejor, hacer la foto en Mendívil; mientras tanto, recortar los gatos y el suelo.
2. La hoja gris azulada de arriba de la pila parece pintura sucia y se lleva el primer tercio de la franja. Arreglo: bajar el encuadre para que el canto llene la franja.
3. No hay menú y la portada no lleva a nada. Arreglo: tres o cuatro enlaces discretos en la fila del nombre (Tablero · Corte y canteado · Carpintería · Cómo llegar).
4. La frase arranca con una medida («Tablero de 2440 × 1220»). Arreglo: empezar por lo que hacen, como C: «Vendemos tablero, lo cortamos a tu medida y le ponemos canto».
5. La frase va a 21 px, encajada sobre los datos, y compite con el bloque de contacto. Arreglo: subirla a unos 26 px, o separarla de la dirección y el teléfono con más aire.
6. En 390 el pie de foto ocupa tres líneas de 11,5 px sobre grava revuelta y el subrayado parece tachar «Aranas (CC BY-SA 3.0)». Arreglo: una línea («Foto de muestra · CEphoto, CC BY-SA») y el crédito completo al pie de página.
7. No hay horario. Arreglo: añadir una línea en cuanto MEGA confirme cuál es (hoy hay tres versiones y Google dice que cierran los lunes).
8. La animación de `filter: brightness` sobre una imagen a sangre de 3420 px obliga a repintar mucho en un móvil flojo. Arreglo: animar la opacidad de un velo oscuro encima, o dejar solo la escala.
9. La dirección (dos líneas) y el teléfono (una) se alinean por abajo y se ven desparejados. Arreglo: alinearlos por la primera línea.

### ¿A la altura de las referencias?
**Casi.** La composición aguanta al lado de Huguet y Nakagawa: la misma sobriedad, el material de portada y una luz
lenta que es Nakagawa sin copiarlo. Lo que no aguanta es la foto. Las de Huguet son de estudio y están dirigidas; esta
es documental, de otra fábrica y de otro material. Con la foto propia, sí.

---

## B · «El almacén»

**Lo que se ve.** Menú de cuatro enlaces arriba a la derecha y el nombre en Ibarra Real Nova a 100 px. Debajo, una fila
de cuatro columnas: qué es, la calle y «Cómo llegar», el horario, y el teléfono con el email. Debajo, un taller a sangre
con torno, plantillas colgadas y estantería de listones. En móvil, dos enlaces de menú, el nombre, el teléfono grande,
la frase, la calle y el horario, y la foto.

### Nota de la rúbrica: 24/40 · carga cognitiva: moderada (2 fallos) · listón de Daniel: 5/10

| # | Heurística | Nota | Evidencia |
|---|---|---|---|
| 1 | Estado del sistema | 2 | Hay menú, pero `#tablero` y `#carpinteria` no existen en la página: el clic no hace nada. |
| 2 | Lenguaje del mundo real | 3 | En la primera pantalla todo es llano. En el arranque de la segunda salen «máquina mural» y «número limitado de piezas», que suenan a letra pequeña. |
| 3 | Control y libertad | 2 | En 390 se esconden «Carpintería» y «Cómo llegar» con `display:none` y no hay menú de recambio. |
| 4 | Coherencia | 2 | Hay dos «Cómo llegar»: el del menú apunta a `#llegar`, que es el id del propio enlace de la fila. La fila de datos mezcla la serif (teléfono) con la sans (calle y horario) sin motivo, y el mailto lleva estilo en línea. |
| 5 | Prevención de errores | 2 | Pone «Lunes a jueves» en la primera pantalla como si fuera seguro, y Google dice que los lunes cierran. Jordan puede ir un lunes y encontrarse cerrado. |
| 6 | Reconocer antes que recordar | 3 | Se ven el menú con las líneas de negocio, el horario y la dirección. |
| 7 | Flexibilidad | 3 | Teléfono, email, mapa y menú. |
| 8 | Estética y mínimo | 2 | Menú (4) + nombre + fila de datos (4 bloques y 8 líneas): unas 10 cosas compiten bajo el nombre (1440, y≈20–330). La foto está llena de trastos: cubos, cajas y la etiqueta de Kleiberit (y≈1080–1150). |
| 9 | Errores | 2 | Neutro. |
| 10 | Ayuda | 3 | Horario, dirección y «Cómo llegar»: lo práctico está. |

### Huellas de IA o de plantilla que quedan
- **La ficha de Google Business convertida en portada:** nombre, qué es, calle, horario, teléfono y email en fila, con
  la foto del local debajo. Es la plantilla de negocio local del suspenso 2, mejor compuesta y sin el verde.
- **Serif cálida sobre #f7f6f2 con tinta «nogal»:** de las tres, la que más se acerca a crema + serif.
- En el texto, ninguna huella fuerte. La línea de demo y el crédito van **debajo del pliegue**, así que en la primera
  pantalla la foto se hace pasar por el taller de MEGA. Eso choca con la decisión de Daniel de marcar las fotos de
  muestra.

### Prueba de la fontanería: **no pasa**
Lo único propio de MEGA son los sustantivos («almacén de tablero», «Mendívil»). Cambia a «Fontanería y calefacción en
Puente de Vallecas desde 1989» y una foto del taller del fontanero, y la pantalla funciona tal cual: menú, rótulo, fila
de horario y teléfono. Encima, la foto es de un **taller de torneado** (torno, balaustres torneados): ni siquiera es el
oficio de MEGA, que corta y cantea tablero.

### Fallos y arreglos
1. La foto es un taller de torneado ajeno, con un bote de Kleiberit a la vista. Arreglo: tablero en pie en el almacén o la máquina mural, mejor si es de Mendívil.
2. Pone un horario sin confirmar en la primera pantalla, y choca con Google (lunes). Arreglo: quitarlo hasta que MEGA lo confirme.
3. El aviso de demo y el crédito quedan bajo el pliegue. Arreglo: llevarlos al pie de la foto, como A y C.
4. Hay anclas rotas: `#tablero` y `#carpinteria` no existen, y «Cómo llegar» se apunta a sí mismo. Arreglo: anclas reales, o quitar los enlaces hasta que existan las páginas.
5. El menú del móvil pierde la mitad sin avisar. Arreglo: los cuatro enlaces en dos líneas, o dejar tres que quepan.
6. Bajo el nombre hay cuatro columnas de datos y encima cuatro de menú. Arreglo: dejar la frase, el teléfono y la dirección, y pasar el horario y el email a la segunda pantalla.
7. La fila de datos mezcla dos familias sin motivo. Arreglo: todos los datos en la sans; la serif solo para el nombre y la frase.
8. El nombre va a 100 px, por encima del máximo de 6 rem, con el menú a 4 px encima, y la cabecera se ve apretada. Arreglo: dejarlo en 96 px y meter de 24 a 32 px de aire entre el menú y el nombre.
9. La segunda pantalla dice «en la máquina mural» y «para un número limitado de piezas». Arreglo: «Cortamos gratis a escuadra si son pocas piezas».
10. Hay un `style=` en línea en el mailto. Arreglo: pasarlo a la hoja de estilos.

### Lo que sí tiene y hay que guardar
- **Ibarra Real Nova** tiene una historia que Daniel entiende sin explicación: el tipo de Joaquín Ibarra, impresor en
  Madrid, redibujado por un madrileño. Es la letra con más raíz de las tres.
- **La persiana** (clip-path de abajo arriba) es el único movimiento con sentido de barrio: la tienda abre por la
  mañana.
- En móvil, **el teléfono justo debajo del nombre** es lo mejor para Casey.

### ¿A la altura de las referencias?
**No.** Es la que más quiere parecerse a Cumella (taller, foto de carrete), pero Cumella pone dos frases y una foto, y
B pone una ficha de contacto y una foto llena de trastos de otro oficio. Es la web de barrio de hace un año, bien
ordenada: justo lo que Daniel dijo que ya no le vale.

---

## C · «La estantería»

**Lo que se ve.** Una retícula fina de filetes, al estilo de Huguet. Cabecera de tres celdas: nombre, dirección y
teléfono con email. A la izquierda, el titular en tres líneas y seis palabras enormes en una grotesca (Tablero, Corte
a medida, Cantos, Encimeras, Puertas, Cubrerradiadores), cada una sobre su filete y con un dato a la derecha. A la
derecha, una foto vertical de un canto de aglomerado. En 390 es todo texto: la foto entra por el borde de abajo.

### Nota de la rúbrica: 27/40 · carga cognitiva: moderada (3 fallos) · listón de Daniel: 6/10

| # | Heurística | Nota | Evidencia |
|---|---|---|---|
| 1 | Estado del sistema | 3 | Los estados de las baldas están bien hechos: al pasar o enfocar, el filete engorda a 2 px, el dato se oscurece y con teclado se tiñe el fondo. |
| 2 | Lenguaje del mundo real | 3 | «Vendemos tablero, lo cortamos a tu medida y le ponemos canto» es lo mejor que se ha escrito en la ronda. En los datos se cuela jerga: «a escuadra», «ABS», «macizo». |
| 3 | Control y libertad | 2 | Las seis baldas son enlaces a anclas que no existen (`#tablero`…`#cubrerradiadores`). |
| 4 | Coherencia | 3 | Una sola familia y un solo sistema de filetes, cifras tabulares en los datos. |
| 5 | Prevención de errores | 2 | «desde 182 € + IVA» no dice «mínimo 5 puertas» (`negocio.md`). El particular que quiere una puerta se lleva una sorpresa. «De 4 a 19 mm» da a entender cualquier grosor, y son 4, 10, 16 y 19. «PVC, ABS, chapa y macizo hasta 15 mm» aplica el límite a todos los cantos, cuando solo es del macizo, y se deja el acrílico. |
| 6 | Reconocer antes que recordar | 4 | La oferta entera a la vista, cada línea con su dato. Jordan encuentra «Corte a medida, gratis si son pocas piezas» en dos segundos. |
| 7 | Flexibilidad | 3 | Teléfono, email y seis entradas directas. |
| 8 | Estética y mínimo | 2 | 13 piezas en la primera pantalla y todo lleva filete: horizontales en cada balda y verticales en la cabecera. Seis palabras al mismo cuerpo de 72 px pesan igual (el «suelo de ruido visual» de la rúbrica). En 390 no hay foto. |
| 9 | Errores | 2 | Neutro. |
| 10 | Ayuda | 3 | El dato junto a cada servicio funciona como ayuda en el sitio. |

### Huellas de IA o de plantilla que quedan
- **El índice gigante con filetes:** una lista de enlaces enormes con un dato pequeño alineado a la derecha. Es el
  recurso de estudio de diseño de 2023–2024, muy repetido en páginas generadas.
- **La tipografía.** Ronzino a 72 px se lee como Helvetica o Inter Display (mira la «t», la «a» y la «C» en 1440,
  y≈500–1100). Por nombre es «poco vista»; por carácter es la típica sans neogrotesca. Es la «típica tipografía» que
  Daniel nombra.
- **La retícula de la cabecera, calcada de Huguet** (tres celdas con filete vertical). Como guiño vale; como marco
  entero es copiar.
- Riesgo del **suspenso 1**: filetes por todas partes, cifras y cajas. En 390 es una tabla de texto sin foto, que se
  acerca a «cajas y tablas, aspecto de formulario».
- En el texto, ninguna huella prohibida. El titular hace tres verbos seguidos, pero son tres cosas ciertas, así que no
  es una huella. Los datos salen de `negocio.md`, aunque tres quedan torcidos (ver fallos).

### Prueba de la fontanería: **pasa, por el contenido**
«Cantos: PVC, ABS…», «Cubrerradiadores: 10 modelos, 18 acabados» y «2440 × 1220» solo los puede decir MEGA. La forma sí
se puede trasladar: una fontanería haría «Calderas: revisión desde 80 €». Pero con esta densidad de dato de oficio es
inconfundible.

### Fallos y arreglos
1. La grotesca a 72 px se lee como Inter o Helvetica. Arreglo: probar las baldas con una candidata que tenga carácter (Canarina, Compagnon) o con la Ibarra de B.
2. Hay 13 piezas, contra la regla «una idea, pocos elementos». Arreglo: dejar cuatro baldas (Tablero · Corte y cantos · Encimeras y puertas · Cubrerradiadores) o bajar la estantería a la segunda pantalla.
3. En 390 la foto queda bajo el pliegue y la primera pantalla es una tabla. Arreglo: poner la foto arriba, al menos media pantalla, y las baldas después.
4. Los filetes verticales de la cabecera, sumados a los horizontales, dan aspecto de tabla. Arreglo: quitar los verticales y dejar filete solo en las baldas.
5. «desde 182 € + IVA» sin mínimo. Arreglo: «desde 182 € + IVA, mínimo 5 puertas», o sacar el precio de la portada.
6. El dato de cantos está mal compuesto. Arreglo: «PVC, ABS, acrílico y chapa; macizo hasta 15 mm».
7. «de 4 a 19 mm». Arreglo: «melamina de 4, 10, 16 y 19 mm».
8. Seis enlaces a la nada. Arreglo: no enseñarle a Daniel enlaces muertos; apuntar a páginas provisionales o quitar el `href`.
9. El aglomerado crudo es el tablero más barato y menos vistoso del almacén. Arreglo: un canto de melamina, o una pila de cantos de colores.
10. El movimiento son seis filetes de 1 px que se trazan en escalera, casi invisibles. Arreglo: que se note (las baldas que entran con el texto) o quitarlo.

### ¿A la altura de las referencias?
**No, todavía.** Toma el marco de Huguet pero no lo que hace bueno a Huguet: Huguet llena la pantalla de material en
tres fotos grandes, y C la llena de letra en seis filas con una sola foto. En 1440 es la más útil. En 390 queda por
debajo de las cuatro referencias, porque es texto sin imagen.

---

## Ranking

| Puesto | Pantalla | Rúbrica | Listón de Daniel | Por qué |
|---|---|---|---|---|
| 1 | **A · El material** | 25/40 | 7/10 | La única que es de verdad «sencilla pero muy atractiva»: una idea, cinco piezas, foto grande y una letra con calma. Sus fallos tienen arreglo (foto, menú, primera palabra de la frase); no son de concepto. |
| 2 | **C · La estantería** | 27/40 | 6/10 | La más útil y la más específica de MEGA, y tiene el mejor texto. Pero sobra texto, la letra es típica, en móvil no hay foto y le acecha el suspenso 1. |
| 3 | **B · El almacén** | 24/40 | 5/10 | Es la plantilla de negocio local bien peinada. No pasa la prueba de la fontanería, la foto es de otro oficio y enseña un horario dudoso. |

C saca más en la rúbrica porque la rúbrica premia que la oferta esté a la vista. El encargo y el gusto de Daniel
premian lo contrario en la primera pantalla: poco, concreto y material. Por eso A va primera.

## Recomendación: desarrollar A, con esto de las otras dos

**De C:**
- El titular: «Vendemos tablero, lo cortamos a tu medida y le ponemos canto.» Sustituye a la frase de A, que empieza
  por la medida.
- **La estantería como segunda pantalla**, justo debajo de la foto, recortada a cuatro baldas, con su dato (ya
  corregido) y sus estados de pasar y enfocar. Así A tiene el camino a los productos sin cargar la primera pantalla.
- Las cifras tabulares en los datos y el `scrollbar-color` con el tema.

**De B:**
- **Ibarra Real Nova** como candidata a letra de A, para probarla contra Wittgenstein en el nombre: la raíz madrileña de
  Ibarra es un argumento que Daniel entiende. Si gana, una sola familia y nada de sans.
- **El teléfono justo debajo del nombre en móvil.**
- **Un menú de cuatro enlaces** en la fila del nombre, que todos se vean también en 390.
- El horario, **solo cuando MEGA lo confirme**.
- La persiana puede competir con la luz lenta de A como único movimiento. Me quedo con la de A (es la del material),
  pero merece la pena probar las dos.

**Antes de enseñárselo a Daniel (bloqueante):**
- Una foto de **melamina o tablero de MEGA vista de canto**. Mejor la propia de Mendívil y, si puede ser, con una
  mano o una persona en el encuadre: es lo que tienen Union y Cumella y les falta a las tres.
- Ningún enlace muerto y ningún dato torcido a la vista.
