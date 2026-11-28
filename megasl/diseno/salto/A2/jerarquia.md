# Portada A2 · «El material»: jerarquía y sistema

El orden y el contenido de los bloques no son míos: son los de `megasl/estrategia/portada-jerarquia.md` (el arquitecto, 28-11-2026), que tiene la evidencia (NN/g, Baymard, Google). Aquí apunto cómo se ve cada bloque y el sistema que lo sostiene. Mi primera propuesta de orden (antes de esa jerarquía) quedó descartada.

## Quién llega y qué necesita (resumen de la jerarquía, §1)
- Llegan quien ya conoce la casa, quien viene de la ficha de Google (que ya le ha dado teléfono, dirección y horario), el profesional y el particular que compara almacenes.
- En los primeros 5 segundos todos buscan lo mismo: quién es, qué hace, dónde está (Vallecas) y por dónde empezar. El teléfono no está en esa lista, así que va al pie, al menú del móvil y a `/contacto/`.

## Qué va en cada pantalla y cómo se ve
0. **Cabecera, en S.** El nombre en las columnas 1–3; el menú (Corte de tablero, Encimeras, Puertas lacadas, Cubrerradiadores, Armarios ↗ y Contacto) en las 4–10; y el botón «Pide precio» en las 11–12. En el móvil: el nombre, «Pide precio» y «Menú» en una sola fila. El menú se abre debajo y al final lleva el teléfono, el WhatsApp, la dirección y «Llámanos antes de venir».
1. **Primera pantalla.** El H1 «Maderas Eugenio García» en L, en la mitad izquierda. En la mitad derecha, en M, la frase («Tablero de 2440 × 1220…» y «O te hacemos la encimera…»), el botón «Pide precio» y el enlace «Escríbenos por WhatsApp»; debajo, la ayuda en S. Después, el canto a sangre y su pie en S. Por abajo asoman el titular «Lo montas tú» y su filete. No hay teléfono ni dirección.
2. **Estantería.** Dos grupos con su titular en L («Lo montas tú» y «Te lo hacemos»), un filete de tinta debajo y las baldas. Cada balda es un enlace entero, con el nombre en M a la izquierda y el dato en M pardo a la derecha. Son 7 baldas con los datos de la jerarquía, ya corregidos.
3. **Profesionales.** «¿Eres carpintero o montador?» en L a la izquierda; a la derecha el texto en M y «Mándanos tu despiece».
4. **La gente.** «Quien te atiende en el mostrador es quien después corta tu tablero.» en L a la izquierda. A la derecha, la foto (la de muestra, hasta tener la de Santiago y Eugenio), la reseña literal en M y la fuente y la nota de Google en S, con el enlace a las reseñas.
5. **Cierre.** «Dinos qué necesitas y le damos forma.» en L, y a la derecha una línea en M, «Pide precio» y WhatsApp, en la misma fila de acciones que la entrada.
6. **Pie, en S.** Cuatro columnas de 3: «Ven al almacén», «Habla con nosotros», «Lo que hacemos» y «Legal». Debajo, la razón social, el CIF y los créditos de las fotos. Aquí, y solo aquí, van el teléfono y la dirección.

## Sistema tipográfico: tres tamaños, un peso, una familia
| Papel | Escritorio / móvil | Interlínea | Dónde (siempre igual) |
|---|---|---|---|
| **L · titular de bloque** | 52 / 34 px | 1,08 | El H1 del nombre, «Lo montas tú», «Te lo hacemos», «¿Eres carpintero…?», «Quien te atiende…» y «Dinos qué necesitas…» |
| **M · lectura y acciones del cuerpo** | 20 / 18 px | 1,4 | Frases, baldas (nombre y dato), reseña y botones y enlaces del cuerpo |
| **S · navegación, dato pequeño y pie** | 14 / 14 px | 1,4 | Cabecera (también su botón), ayuda bajo el botón, pies de foto, fuente de la reseña y pie de página |
- Letra: Wittgenstein (OFL). Un solo peso, el 400. No hay negritas ni palabras de otro color.
- Lo comprobé en el navegador: a 1440 solo hay 14, 20 y 52 px, y a 390 solo 14, 18 y 34 px, todos en peso 400 (`work/inter.cjs`).
- Cifras tabulares y de altura de mayúscula en toda la página.

## Retícula
- 12 columnas, margen de 40 px y medianil de 24 px. En el móvil, 4 columnas, margen de 20 px y medianil de 16 px.
- Todo empieza en la columna 1 o en la 7: los titulares a la izquierda (1–6) y el contenido a la derecha (7–12). La cabecera es la excepción (1–3, 4–10 y 11–12) y el pie va en 4 columnas de 3.
- De 761 a 1180 px el menú baja a su propia fila. De 761 a 960 px el contenido ocupa 10 columnas, debajo del titular.
- Ritmo vertical en múltiplos de 8 px. Entre bloques, 128 px en escritorio y 72 px en móvil.
- Filetes: uno de tinta debajo de cada titular de grupo, uno claro entre baldas y uno de tinta encima del pie.

## Color
Blanco de melamina #F3F3F0, tinta #26211C (14,4:1) y pardo #6B6157 (5,4:1). La chapa #E4D4B6 solo se usa en la selección y en el fondo de la balda al pasar el ratón. No hay acento.

## Movimiento (uno)
Al cargar, se va un velo oscuro de encima del canto (opacidad de 0,4 a 0 en 2,4 s): es la luz llegando al material. Solo se anima la opacidad y la imagen no se repinta. Con `prefers-reduced-motion` no se mueve nada.
