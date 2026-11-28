# Portada A2 · «El material»: jerarquía y sistema (ronda 2)

El orden y el contenido de los bloques salen de `megasl/estrategia/portada-jerarquia.md` (el arquitecto). Los cambios de esta ronda, de `megasl/calidad/decision-r1.md`. Aquí va cómo se ve cada cosa y el sistema que lo sostiene.

## Quién llega y qué necesita (jerarquía, §1)
En los primeros 5 segundos, quien llega busca quién es esto, qué hace, dónde está (Vallecas) y por dónde empezar. El teléfono y la dirección van al pie, al menú del móvil y a `/contacto/`.

## Qué va en cada pantalla y cómo se ve
0. **Cabecera, en S.** El nombre (columnas 1–3), el menú (Corte y canteado, Encimeras, Puertas lacadas, Cubrerradiadores, Armarios ↗ y Contacto; columnas 4–10) y «Pide precio» **con contorno** (11–12). En el móvil: el nombre y, a la derecha, «Pide precio» con contorno y la palabra «Menú». Todo mide 44 px, y la marca baja a dos líneas a 320 sin que nada se pise.
1. **Primera pantalla, la única composición partida.** A la izquierda, el H1 «Maderas Eugenio García» en L (columnas 1–6). A la derecha (7–12), la frase en M y una fila de acciones: «Pide precio» (**el único botón relleno de la pantalla**) y «Escríbenos por WhatsApp» como enlace. Debajo, el canto a sangre, con altura `clamp(360px, 100svh − 440px, 560px)` (4:3 en el móvil) y el aviso de muestra dentro de la foto. Abajo asoman el rótulo «Lo montas tú» y su filete a 720, 844 y 900 px de alto.
2. **Estantería.** Dos grupos con rótulo en M sobre un filete de tinta, separados 48 px. Cada balda es un enlace entero: el nombre en M (columnas 1–6), el dato en M pardo (7–11) y una flecha en la 12 que se mueve 4 px al pasar o al enfocar. En el móvil, el chevron va junto al nombre.
3. **Profesionales.** Una franja de lectura en las columnas 1–9: el titular en L, el párrafo en M (máximo 34 em) y el enlace «Mándanos tu despiece». No hay columna derecha.
4. **La gente de Mendívil.** El rótulo va en M con su filete. La foto manda: columnas 1–7, en 3:2. La reseña va entera en M, con la comilla colgada, y debajo, en S, su origen («ficha Armarios Madrid Online») y el enlace que dice adónde lleva.
5. **Cierre.** Una franja en las columnas 1–9: el titular en L sin punto final, «Una foto, un boceto o unas medidas apuntadas nos valen para empezar» (la única vez que sale) y la misma fila de acciones que la entrada.
6. **Pie, en S.** Cuatro columnas de 3 y la razón social en las columnas 1–7. Aquí, y solo aquí, van el teléfono y la dirección. En el móvil, los enlaces miden 44 px.

## Sistema tipográfico: tres tamaños, un peso, una familia
| Papel | Tamaño (escritorio / móvil) | Interlínea (rejilla de 4 px) | Dónde (siempre igual) |
|---|---|---|---|
| **L · titular** | 3,25 rem (52 px) / 2,125 rem (34 px) | 56 / 40 px | El H1 del nombre, «¿Eres carpintero o montador?» y «Dinos qué necesitas y le damos forma» |
| **M · lectura, rótulo y acción** | 1,25 rem (20 px) / 1,125 rem (18 px) | 28 / 28 px | Frases, rótulos de sección (sobre filete de tinta), baldas, reseña y botones y enlaces del cuerpo |
| **S · navegación y dato pequeño** | 0,875 rem (14 px) | 20 px | Cabecera, avisos de foto, origen de la reseña y pie |
- Letra: Wittgenstein (OFL), en peso 400 en todo. `h1, h2 { font-weight: 400 }` evita la negrita que pone el navegador.
- Comprobado en el navegador: a 1440 solo hay 14/20, 20/28 y 52/56 (y 20/20 en el texto del botón). A 390, 14/20, 18/28 y 34/40.
- Las cifras van con su espaciado por defecto. Las de esta letra ya son tabulares, así que no se fuerza ninguna variante. Las cifras y su unidad van con espacio duro, y «M-30» no se parte.
- Medida máxima: 34 em en M (unos 72 caracteres), comprobada a 1920 y a 2560.

## Alineación
En la entrada, el texto M se alinea **por la altura de mayúscula** con el titular L, no por la línea base. El desfase sale de las métricas de la letra (ascendente 1,065, descendente 0,435, mayúscula 0,700): `padding-top: 0.105rem` (1,7 px). En el móvil se apilan y no hace falta.

## Retícula
- 12 columnas, margen de 2,5 rem (40 px) y medianil de 1,5 rem (24 px). En el móvil, 4 columnas, 20 px y 16 px.
- Los cortes van en em: 47,5 em (760 px), 60 em (960 px) y 73,75 em (1180 px), más uno para pantallas bajas (≤ 47,5 em de alto) que recorta el aire para que la estantería siga asomando.
- De 761 a 960 px, todo el texto llega a la columna 12 (un solo borde derecho) y lo limita la medida.
- Ritmo vertical en múltiplos de 8 px: 128 px entre bloques distintos y 48 px entre los dos grupos de la estantería.

## Color
Blanco de melamina #F3F3F0, tinta #26211C (14,4:1) y pardo #655B52 (5,96:1, APCA Lc 75). La chapa #E4D4B6 solo se usa en la selección y en el subrayado interior del botón al pasar. Los enlaces se subrayan con su color al 55 %. No hay acento.

## Movimiento (uno)
Un velo de tinta al 40 % sobre el canto se va en 1,6 s cuando la foto **ya está decodificada** (`img.decode()`), no al pintar la página, así que se ve también con una red lenta. Sin JS no hay velo y con `prefers-reduced-motion` no se mueve nada. Aparte quedan las respuestas a la acción: la flecha de la balda se mueve 4 px y el botón se encoge a 0,97 al pulsarlo.
