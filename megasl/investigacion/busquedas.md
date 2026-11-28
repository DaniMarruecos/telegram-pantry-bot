# Búsquedas y competencia por producto — MEGA (megasl.com)

Fecha: 28-11-2026. Autor: investigador de búsquedas de la oficina.
Completa `investigacion/competencia.md` (26-11-2026), que ya analiza a fondo los almacenes de corte de Madrid.
Aquí el foco es qué busca la gente, qué le sale arriba y qué tiene que tener la página de MEGA para ganar.

## Cómo se ha hecho y qué límites tiene

- **Google Suggest (autocompletado): bloqueado.** `suggestqueries.google.com` devuelve 403 desde el proxy de la
  sesión (log en el scratchpad, `00-google-suggest-bloqueado.txt`). No hay autocompletado real.
- **WebSearch** solo funciona desde EE. UU.: para "encimera a medida Madrid" mezcla resultados de Houzz de Massachusetts.
  Lo he usado poco.
- **Parallel Search** (búsqueda + lectura de páginas) ha sido la herramienta principal. Devuelve las páginas más
  relevantes para cada consulta. **Es una aproximación a la primera página de Google, no el ranking real.**
- **Sin volúmenes de búsqueda** (no hay Keyword Planner ni Search Console). Las intenciones y las prioridades son
  inferencias.
- **"Otras preguntas de los usuarios"**: sin acceso a la página de resultados de Google, las he sacado de las FAQ de las
  páginas que salen arriba, de foros (Forocoches, Sólo Arquitectura, Foromadera) y de reseñas de Google Maps.
- Crudos con los resultados de cada búsqueda: `/tmp/claude-0/-home-user-telegram-pantry-bot/4cb1a656-fbcb-52c7-b8ab-a23c9aae1301/scratchpad/oficina/busquedas/`.

Leyenda: **[V]** lo dice la fuente citada (leída el 28-11-2026). **[I]** inferencia mía. **[confirmar]** hay que
preguntarlo al negocio antes de publicarlo.

---

## Lo esencial en 8 puntos

1. **"Encimera a medida Madrid" la ocupan los marmolistas.** Arriba salen talleres de piedra, cuarzo y porcelánico
   (encimerasamedida.com, encimeria.com, mundoencimera.com, encimerastone.com, encimerasmadrid.es) y las cadenas
   (Obramat, Leroy Merlin, IKEA) [V]. **Ningún almacén de Madrid tiene una buena página de encimera de madera, laminada
   o compacta cortada a medida.** El Corte Maderero tiene una, pero es texto genérico, sin precio y sin decir qué
   necesita para presupuestar [V]. Es el hueco más claro [I].
2. **Las cadenas dejan fuera justo lo que hace un taller.** Leroy Merlin "no realiza el corte de encimeras macizas" y
   solo corta en recto la laminada comprada allí [V]. Obramat (antes Bricomart) "no dispone de servicio de corte de
   tableros" [V]. Leroy no hace vaciados ni cajeados en el corte de tablero [V]. Bauhaus solo corta la madera comprada
   allí, en ángulo recto [V].
3. **Las mejores páginas de encimera dan un rango de precio y dicen qué necesitan para presupuestar.** Encimeria pide
   "1 foto + largo aproximado + nº de tramos + isla (sí/no) + frente (sí/no)" [V]. Obramat pide las cotas de los
   muebles bajos y la posición del centro de los huecos de placa y fregadero [V]. IKEA publica de 99 a 189 €/metro
   la laminada a medida [V].
4. **Para "corte de tablero a medida Madrid", MEGA ya sale entre los primeros** con su página de corte y canteado
   (la herramienta la devuelve junto a Semasa, Cubomural, Huertas y El Corte Maderero) [V lo devuelto; I la posición].
   El problema es la página, no la visibilidad: no dice qué pedir, cuánto cuesta ni cuánto tarda [V].
5. **Cortar tableros que no compraste allí es una búsqueda con poca oferta.** Leroy, Bauhaus y BricoCentro no lo hacen
   [V]. Una reseña de Brico-todo lo resume: "De los pocos sitios de Madrid donde aún hacen cortes de tableros que no son
   comprados en la tienda" [V]. Brico-todo cobra 2,50 €/corte (hasta 2 cm) y 3,50 € (más de 2 cm) [V].
   Si MEGA lo hace, es un argumento claro [confirmar].
6. **Publicar tarifas de servicio es normal en Madrid**: Tableros Huertas (canteado 1,20–2,00 €/ml + IVA, especiales a
   60 €/h), Brico-todo (por corte), IKEA y Obramat (€/ml de encimera) [V]. En Vallecas nadie lo hace [V].
7. **MEGA ya tiene dos páginas que funcionan como modelo**: la de puertas lacadas (más de 20 modelos con precio en
   block e instalada) y la de cubrerradiadores (regla de medida por modelo) [V]. Salen arriba para sus búsquedas [V lo
   devuelto]. Las demás líneas deberían copiar ese patrón [I].
8. **El formulario actual de MEGA frena**: obliga a dar dirección postal, teléfono y captcha, y no deja adjuntar
   archivo [V, megasl.com/contacto]. Semasa y El Corte Maderero aceptan foto, plano o Excel de hasta 8 MB [V].

---

## 1. Encimeras a medida (prioridad alta)

### 1.1 Búsquedas

| Búsqueda | Intención [I] | Quién sale [V] | Qué ofrece la mejor página [V] | Qué necesita la página de MEGA |
|---|---|---|---|---|
| encimera a medida madrid | Comprar e instalar; casi siempre piedra o porcelánico | encimerasamedida.com (Fuenlabrada), encimeria.com, Obramat, mundoencimera.com, El Corte Maderero, encimerastone.com, encimerasmadrid.es | Encimeria: tres niveles de precio (Esencial, Equilibrada, Especial), qué incluye y qué no, qué lo sube y lo baja, formulario con largo por tramos, isla, frente y fotos | No competir en piedra. Página "Encimeras de madera, laminadas y compacto a medida" con materiales reales de MEGA [confirmar cuáles, pregunta 5 de `negocio.md`] |
| encimeras de cocina a medida madrid precio | Saber cuánto cuesta antes de llamar | Encimeria, Obramat (cuarzo desde 133 €/ml, porcelánico desde 145 €/ml, IVA incl.), Cronoshare y Chic & Decó (guías de precios) | Obramat: precio por metro lineal con formato 2 × 62 cm y qué entra en ese precio | Un "desde" por material y por metro, y qué incluye: corte, huecos, canto, copete, recogida o entrega [confirmar cifras] |
| encimera madera maciza a medida madrid / encimera de roble a medida | Madera natural, estética | Leroy Merlin (haya 250 × 65 × 3,8 a 153 €, roble a 267 €), Obramat (haya 360 × 63 × 3,8 a 185 €), Tu Trocito (desde 74,10 €), Brico Markt (Valencia, tabla de precios), El Corte Maderero | Brico Markt: tabla con madera, grosor, medida y precio con y sin IVA; corte a medida | Alistonado macizo de MEGA (abeto, roble, haya) como encimera, con tabla de grosores y precio orientativo [confirmar]. Explicar cuidado y acabado |
| encimera laminada a medida | Barata, sustituir la antigua | IKEA (99–189 €/metro), configurador de Leroy (lineal, L o U; copete; placa y fregadero; instalación), Evasar Fuenlabrada (formica 32,42 €/ml en tiras de 3,60 m, solo recogida) | Leroy: configurador por forma con medidas AB, BC, CD, copete y opción de instalación | Formulario por forma (recta, L, U) con medidas por tramo y huecos. Decir si MEGA hace los huecos de placa y fregadero [confirmar] |
| encimera compacto hpl a medida / encimera compacta | Resistencia al agua; baños y cocinas | Leroy (compacta 12–13 mm en su configurador), Tu Trocito (desde 49,64 €), Casa Curino (Fundermax 12 mm), páginas de cabinas sanitarias | Casa Curino: explica qué es el compacto, cantos posibles (recto, bisel, inglete), 12 mm | Página de compacto Abet como encimera, con formatos reales. Ojo: en el catálogo de MEGA casi todos los colores son de 2100 × 1860 × 12 mm; solo el blanco viene en 3050 × 1300 [V megasl.com]. Una encimera de más de 2,1 m llevaría junta salvo en blanco [I, confirmar] |
| cortar encimera a medida / cortar encimera madera maciza | Ya tiene la encimera; quiere el corte o el hueco | Leroy (solo laminada comprada allí, nunca maciza), Bauhaus (solo comprada allí), Tableros Huertas (corta encimeras de aglomerado aportadas por el cliente), Habitissimo (cortar encimera de madera, 100–200 €) | Huertas: lista de lo que acepta cortar y en qué condiciones | Servicio "te cortamos y hacemos los huecos de la encimera que ya tienes", si MEGA lo hace [confirmar]. Nadie de la zona lo explica bien [I] |
| hueco placa encimera precio / cortar encimera vaciado placa | Precio del hueco | Chic & Decó y Cronoshare: 25–60 € por hueco [V] | Ninguna página local lo explica [V en lo leído] | Precio por hueco publicado y qué hace falta (la plantilla o la ficha del fabricante de la placa) [confirmar precio] |
| encimera a medida vallecas | Cerca de casa | No sale ninguna página específica; salen marmolistas de Madrid [V] | — | La página de encimeras con la dirección, el barrio y "ven a verlas a Mendívil 24" [I] |

### 1.2 Cómo son las páginas que salen arriba

| Página | Qué pide al cliente | Precio orientativo | Cómo se pide | Fuente |
|---|---|---|---|---|
| **encimeria.com** (Madrid y Guadalajara) | Nombre, localidad, email; largo total aproximado (±5 cm, sumando tramos en L o U); fregadero sobre o bajo encimera; frente (alto y largo); isla (fondo y largo); material; fotos | Tres niveles sin cifra (€, €€, €€€); cálculo por €/ml con fondo hasta 65 cm; lista de lo que incluye (medición, copete hasta 5 cm, hueco de placa y fregadero sobre encimera, grifo) y de lo que no (IVA, desmontaje) | Formulario → medición en casa (incluida) → fabricación → instalación. Presupuesto por email | https://encimeria.com/ |
| **Obramat** | Cotas de los muebles bajos con el vuelo frontal y lateral; posición del centro de los huecos; especificaciones de encastre del fabricante del electrodoméstico | Cuarzo desde 133 €/ml y porcelánico desde 145 €/ml, IVA incluido, en 2 × 62 cm; vaciados especiales según plano | En el almacén, en 4 pasos: medir, elegir material, plano de corte y vaciados, recoger o entrega en obra en 24 h | https://www.obramat.es/sobre-obramat/servicios-profesionales/encimeras-de-cocina-a-medida |
| **Leroy Merlin, configurador** | Laminada o compacta; acabado (8 refs.); forma lineal, L o U con medidas en metros; copete y remates; fregadero, grifo y placa; instalación sí o no | El configurador calcula; medición 40 € (se descuenta); instalación desde 150 € hasta 3,6 m y 55 €/ml adicional; madera +67 € | Online, con pago o financiación a 18 meses | https://amedida.leroymerlin.es/encimeras-laminadas-a-medida · https://www.leroymerlin.es/servicios/servicios-de-encimera/medicion-para-instalacion-de-encimera-de-madera-laminada.html |
| **IKEA** | Largo y fondo; posición de fregadero y placa; tramos de una esquina por separado | 99–189 €/metro según modelo | En tienda o por teléfono (900 400 922) | https://www.ikea.com/es/es/cat/encimeras-laminadas-medida-700427 |
| **encimerasamedida.com** (Fuenlabrada) | Nombre, teléfono o email, tipo de proyecto (incluye "Soy profesional"), texto libre | Sin precio. Promete "respuesta el mismo día" | Contacto → visita al taller → presupuesto → medición → fabricación → instalación (6 pasos) | https://encimerasamedida.com/ |
| **El Corte Maderero** (vecino, 28018) | Formulario general con tipo de presupuesto y archivo (8 MB) | Sin precio | Formulario, teléfono | https://elcortemaderero.es/cocinas/encimeras-de-cocina-madrid |
| **Kitchenmania** (Illescas) | — | Fichas de material con precios; plazos escritos (5–7 días hábiles desde la medición) | Separa las fichas por situación: "cambiar solo la encimera" o "encargarla como profesional para una obra" | https://kitchenmania.es/ |

### 1.3 Huecos donde MEGA puede ganar en encimeras [I]

1. **Madera, laminado y compacto a medida en un almacén de Madrid.** Los marmolistas no lo trabajan y las cadenas no lo
   cortan bien (Leroy no corta macizas; Obramat no corta tablero).
2. **"Te corto la encimera que ya tienes"**, con huecos de placa y fregadero. Lo busca quien compró en IKEA o Leroy y no
   le dejan cortarla allí [confirmar si MEGA lo hace].
3. **Para el carpintero o el montador**: encimera cortada, con huecos y canteada, lista para recoger en Vallecas.
   Kitchenmania separa esa entrada para profesionales y nadie más en Madrid lo hace en madera o laminado.
4. **Precio orientativo por metro y por hueco.** IKEA, Obramat y las guías de precios ya ponen cifras; un almacén que
   las ponga se lleva la confianza de quien compara.

### 1.4 Qué debe tener la página de encimeras de MEGA

- Título y H1 del tipo "Encimeras a medida de madera, laminado y compacto en Madrid (Vallecas)" [I].
- Materiales que MEGA trabaja de verdad, con foto real y grosor [confirmar].
- Precio "desde" por metro lineal y por hueco, con IVA dicho claro [confirmar].
- Qué necesitamos para darte precio, en una línea: forma (recta, L, U), largo de cada tramo, fondo, material y una foto.
  Opcional: la ficha de la placa y el fregadero.
- Tres caminos: recoger en el almacén, entrega o instalación [confirmar cuáles ofrece MEGA].
- Formulario corto con adjunto (foto, croquis a mano o PDF) y botón de WhatsApp [confirmar el número].
- FAQ con las preguntas reales (ver §10).

---

## 2. Corte de tablero a medida (prioridad alta)

### 2.1 Búsquedas

| Búsqueda | Intención [I] | Quién sale [V] | Qué ofrece la mejor página [V] | Qué necesita la página de MEGA |
|---|---|---|---|---|
| corte de tablero a medida madrid | Llevarse piezas cortadas; particular o profesional | Leroy (configurador y servicio), Tableros Huertas, Bauhaus, Hipertablero, Cubomural, El Corte Maderero, **megasl.com** | Huertas: normas de corte (saneado de 5 mm por lado, merma de 4 mm por corte, veta, se paga el tablero entero), cuatro vías de pedido y tarifas | Reglas del taller, plazo, precio o tarifa, y cómo mandar el despiece (Excel, foto, PDF) |
| cortar tablero a medida madrid precio / cuánto cuesta cortar un tablero | Precio | Huertas (recargo del 10–25 % sobre el tablero entero; especiales a 60 €/h + IVA), Brico-todo (2,50 o 3,50 € por corte en tableros ajenos), Madera Fina (€/m² al momento) | Madera Fina: "Qué entra en el precio / Aparte / El mínimo / No entra" | Decir qué es gratis (el corte a escuadra ya lo es [V megasl.com]) y desde cuántas piezas se cobra [confirmar] |
| corte de madera a medida cerca de mí / corte tableros vallecas | Cerca y rápido | megasl.com, Tableros Muñoz Cuenca (28038), El Corte Maderero (28018), directorios | Semasa crea una página por municipio ("Corte de tableros a medida en Boadilla del Monte", Móstoles) con FAQ local | Barrio, cómo llegar (metro Puente de Vallecas, bus 141, ya en `/contacto` [V]), horario único y ficha de Google al día |
| cortan tableros no comprados en la tienda madrid | Ya tiene el material | Brico-todo (sí, con tarifa), Cubomural ("puedes traer tus propios tableros"), Huertas (con condiciones) | Brico-todo: tarifa por corte y límites (hasta 5 cm de grosor, nada de maderas muy duras) | Decir sí o no, y en qué condiciones [confirmar]. Es un argumento fuerte frente a Leroy, Bauhaus y BricoCentro |
| leroy merlin corte madera (navegacional) | Comparar con la gran superficie | Leroy: gratis si compras allí, pieza mínima 23 × 23 cm, solo cortes de lado a lado, ni vaciados ni cajeados, canteado solo en tienda | Diagrama de cómo corta la sierra mural | Una tabla honesta "qué hacemos que no hace una gran superficie": canteado de formas, macizo hasta 15 mm, bisagras, piezas pequeñas [V servicios de MEGA; confirmar pieza mínima] |
| corte de tableros online / con precio | Pedir sin ir | Leroy, Madera Fina, Tahubrico, Maderas y Chapas, Samper | Precio al momento; plano del despiece; envío | A corto plazo, formulario con plantilla de despiece. El configurador con precio es un paso posterior (ver `competencia.md` §3.3) |

### 2.2 Cómo son las páginas que salen arriba

| Página | Qué pide | Precio | Plazo | Cómo se pide | Fuente |
|---|---|---|---|---|---|
| **Tableros Huertas** | Tipo de tablero, decorado, grosor, medidas, piezas, lados a cantear | Recargo 10–25 %; especiales 60 €/h; canteado 1,20–2,00 €/ml + IVA | Igual que el corte | Almacén, teléfono, email o tienda online con módulo de despiece | https://www.tableroshuertas.es/huertas_cortetableros.htm · https://www.tableroshuertas.es/huertas_canteadotableros.htm |
| **Semasa** (Villaviciosa) | Material, grosor, medidas en mm, cantidad y cantos; adjunto PDF, imagen o Excel (8 MB); "¿para cuándo lo necesitas?" | Sin precio: "envíanos el despiece y te damos precio" | Se confirma | 3 pasos: envía el despiece → te damos precio → lo preparamos | https://semasamaderas.com/corte-de-tableros-a-medida/ |
| **Brico-todo** (Salamanca) | Medidas en el mostrador | Tarifa publicada por corte en tableros ajenos; descuento del 25 % al comprar tablero entero | Corte al momento; canteado en 1–2 días | Ir con las medidas; llegar 15–20 min antes del cierre | http://www.bricotodo.com/tablerosamedida.htm |
| **Madera Fina** (Consuegra, online) | Material, grosor, largo, ancho, extras, unidades | Desde 55,05 €/m² melamina con canto incluido; mínimo por línea | 15–18 días hábiles | Presupuestador al momento, sin registro; croquis tras el pedido | https://maderafina.es/tableros |
| **Maderas Pérez** (Malasaña) | Medidas, material y dónde lo quieres | "Te pasamos el precio. Si te encaja, pagas" | — | 5 pasos con iconos | https://www.maderas-perez.es/ |
| **Maderas y Chapas** (Fuenlabrada) | Planificador de cortes | Precio en la tienda online | 24/48 h hábiles; envío en la Comunidad de Madrid | Online o WhatsApp | https://maderasychapas.net/cortes-a-medida/ |
| **Cubomural** | Medidas, croquis, fotos, tipo de tablero, grosor, acabado, herrajes | Sin precio | — | WhatsApp, 4 pasos, FAQ | https://www.cubomural.com/servicio-de-corte-de-tableros |
| **megasl.com** (hoy) | Nada concreto | "Gratuito para cortes a escuadra y número limitado de piezas" | — | "Pida presupuesto gratis" → formulario con dirección obligatoria | https://www.megasl.com/servicios/corte-y-canteado-de-tableros |

### 2.3 Huecos en corte [I]

1. **Precio y plazo en Vallecas.** Muñoz Cuenca y El Corte Maderero no publican ni uno ni otro [V `competencia.md`].
   "Corte gratis a escuadra" ya es una oferta; falta concretar cuántas piezas y qué cuesta lo demás [confirmar].
2. **Tableros ajenos y piezas pequeñas.** Leroy no corta por debajo de 23 × 23 cm [V]. Brico-todo corta desde 7 cm [V].
3. **Lo que no hace la sierra de una gran superficie**: canteado de formas y de macizo hasta 15 mm, bisagras, fresado,
   ingletes y falseados [V servicios de MEGA]. Ponerlo en una tabla frente a la gran superficie.
4. **Despiece por archivo.** Huertas tiene plantilla Excel; Semasa acepta Excel, PDF y foto. MEGA hoy no deja adjuntar nada.

---

## 3. Melamina

| Búsqueda | Intención [I] | Quién sale [V] | Qué ofrece la mejor página [V] | Qué necesita MEGA |
|---|---|---|---|---|
| melamina cortada a medida madrid | Piezas para un mueble | megasl.com (portada y corte), Cubomural, Muñoz Cuenca, Semasa, J. Martínez | Madera Fina: dónde conviene la melamina y dónde no (exterior, zonas mojadas), grosores, precio por m² | Carta de decorados real (colección Terra, unicolores, textiles [V `negocio.md`]) con fotos sin marca de agua y "ven a verla a la exposición" |
| tablero melamina blanca precio | Precio del tablero entero | Leroy (fichas con precio), Maderas y Chapas (desde 50,58 €), foromadera | Precio del tablero entero por grosor | La página "Ofertas" de MEGA anuncia precio de melamina blanca y textil, pero no muestra cifra [V `competencia.md`]. Poner el precio o quitar el anuncio [confirmar] |

Hueco [I]: la melamina es la puerta de entrada al corte. Basta con integrarla en la página de corte (decorados +
grosores + precio de tablero entero), sin página propia por ahora.

---

## 4. Compacto HPL

| Búsqueda | Intención [I] | Quién sale [V] | Qué ofrece la mejor página [V] | Qué necesita MEGA |
|---|---|---|---|---|
| compacto hpl a medida madrid / tablero compacto fenólico corte a medida | Piezas resistentes al agua: baño, encimera, mesa, taquilla | Meka3, IT Sistemas (cabinas sanitarias), Hermanos Guillén (Alcorcón, distribuidor Formica Compact), Abet Laminati (sucursal en Alcalá), Bellum (Valencia), **megasl.com/productos/tableros/tablero-compacto/** | Hermanos Guillén: tabla de formatos por grosor. Pero "no realizamos cortes ni mecanizados a medida" [V] | Ya sale. Le falta "te lo cortamos y canteamos", usos (encimera de baño, lavabo, mesa, taquilla), precio orientativo [confirmar] y formulario |
| abet laminati madrid | Navegacional, profesional | Abet (Alcalá de Henares), J. Martínez (marca Abet en su web) | — | Nombrar Abet en el título de la página de compacto |
| ¿es lo mismo HPL que compacto? (pregunta) | Duda de material | Madera Fina: "No. El compacto es resina prensada en todo el grosor" | Comparativa clara | Una línea que lo explique |

Hueco [I]: en Madrid no hay una página clara de "compacto cortado a medida" para el particular o el carpintero; salen
industriales de cabinas o distribuidores que no cortan. MEGA ya trabaja Abet y ya sale.
Aviso [confirmar]: Hermanos Guillén dice que Formica "sustituye a las gamas anteriormente distribuidas de Abet
Laminati" [V, hguillen.com]. Conviene preguntar a MEGA si sigue trabajando Abet y en qué formatos.

---

## 5. Puertas (lacadas, madera, seguridad)

| Búsqueda | Intención [I] | Quién sale [V] | Qué ofrece la mejor página [V] | Qué necesita MEGA |
|---|---|---|---|---|
| puertas lacadas blancas madrid precio instaladas | Cambiar puertas de casa | **megasl.com/ofertas/puertas-lacadas-en-blanco/**, Puertas Sarmiento (colocada desde 290 €), Puertas de la Marina (desde 175 €, mínimo 5), Bricomoraleja (block 80–380 € sin IVA), Habitissimo (media 150 €/ud) | MEGA: más de 20 modelos con precio en block e instalada (Liso 182 € / 243 €; Mapi 185 € / 246 €; Mara 201 € / 271 €…), transporte incluido, mínimo 5 puertas, Madrid capital, IVA no incluido | Ya compite con precio. Falta: página ligera (hoy pesa 12 MB [V auditoría]), las condiciones arriba y no en letra pequeña, y fotos de cada modelo |
| puertas acorazadas madrid precio instalada | Seguridad | Puertas Sarmiento (Kiuso 1.600–1.800 € sin IVA), Roconsa (705–2.439 €), Bricomoraleja | Precio cerrado con instalación y retirada de la antigua | MEGA vende acorazadas [V `/productos`]; sin precio. Baja prioridad hasta saber si les interesa [confirmar] |

Nota para `negocio.md` [confirmar si sigue vigente]: la página de MEGA arranca en 182 € en block y 243 € instalada
(modelo Liso). 201/271 € es el precio de los modelos Mara, Olas, 200, 300, 500 y 600 [V].

---

## 6. Cubrerradiadores

| Búsqueda | Intención [I] | Quién sale [V] | Qué ofrece la mejor página [V] | Qué necesita MEGA |
|---|---|---|---|---|
| cubrerradiadores a medida madrid / cubre radiador a medida precio | Tapar el radiador, mueble a medida | **megasl.com/productos/cubreradiadores**, Portobello Street (desde 158 € con carrito), El Corte Maderero (texto), MADECO (guía de medida), Cajonerasfama, Francisco López | MEGA: cinco modelos (Serena, Veritas, Veritas con cajón, Caelum, Glass) con la regla de medida de cada uno y corte de rodapié sin coste. Portobello: precio por medida | Precio "desde" por modelo [confirmar]. Formulario con las tres medidas del radiador y una foto. Ojo: armariosmadrid.online también compite aquí; decidir qué web se queda la búsqueda [I, `competencia.md`] |
| cómo medir un cubrerradiador (pregunta) | Informacional | MADECO (holguras 8/6/5 cm), MEGA (regla por modelo) | Guía de medida | MEGA ya la tiene. Ponerla como paso del formulario |

Nota para `negocio.md`: la regla "+5 ancho, +3 alto, +5 fondo" es del modelo Serena. Veritas pide al menos +8 cm de
ancho; Veritas con cajón, +15 cm de alto; Caelum, +6 de ancho y +5 de alto; Glass, +8, +4 y +6 [V megasl.com].

---

## 7. Frentes e interiores de armario, cajoneras

| Búsqueda | Intención [I] | Quién sale [V] | Qué ofrece la mejor página [V] | Qué necesita MEGA |
|---|---|---|---|---|
| frentes de armario a medida madrid / puertas de armario empotrado a medida precio | Cambiar puertas del armario | Lola Mados (armario 2 m, 1.362 € con IVA), Cajonerasfama (frentes "desde" 175 € abatible a 665 €, con la regla de medida mínima), carpinteriamedidamadrid.com (1.350 €/ml melamina, mínimo 1.800 €), Ikono Henares (tres ejemplos con precio), Puertas Ginés | Precio por ejemplo concreto ("armario de 2,50 × 2 m: 1.440 €") | El armario instalado ya lo cubre armariosmadrid.online. En megasl.com tiene sentido **el frente o el interior en kit mecanizado para montar tú** [V `negocio.md`], que casi nadie ofrece con página propia [I] |
| interior de armario a medida kit montaje / cajonera a medida madrid | Montar por su cuenta | Gradenes Cuesta (tabla de cajoneras por altura y nº de cajones), Lola Mados (presupuesto online de interiores), MADECO (páginas de precios de cajoneras) | Tabla de medidas y precio por cajonera | Medidas estándar, precio del kit [confirmar] y qué llega: piezas cortadas, canteadas y taladradas |

Hipótesis a comprobar con datos reales: búsquedas del tipo "frentes de armario para montar" o "interior de armario en
kit" tienen poca oferta local. No he podido medir su volumen.

---

## 8. Escaleras y peldaños

| Búsqueda | Intención [I] | Quién sale [V] | Qué ofrece la mejor página [V] | Qué necesita MEGA |
|---|---|---|---|---|
| escaleras de madera a medida madrid | Obra de carpintería | Escaleras Bonilla, Evasar (Fuenlabrada; peldaños, balaustres, pasamanos), World Stairs (peldaño de pino 45–60 €; de cajón 85–95 €), Madera y Arte | World Stairs: precio por peldaño | Baja prioridad [I]: es obra de especialista. MEGA puede atender "peldaños de madera a medida", "mamperlán" o "balaustres" como venta de almacén con mecanizado [V `/productos`], dentro de la página de madera maciza |

---

## 9. Canteado y mecanizado

| Búsqueda | Intención [I] | Quién sale [V] | Qué ofrece la mejor página [V] | Qué necesita MEGA |
|---|---|---|---|---|
| canteado de tableros madrid / precio metro canteado | Acabar las piezas | Tableros Huertas (tarifa por ml y medidas mínimas de pieza: 140 × 70 mm), Cubomural, Tableros Martínez (canteado de curvas) | Huertas: precio por metro según grosor de canto y medidas mínimas | MEGA cantea formas y macizo hasta 15 mm [V]. Precio por metro [confirmar] y foto real de un canto de macizo |
| mecanizado de tableros madrid / taladro bisagras tablero | Bisagras, ranuras, cajeados | Cubomural (bisagras, cajeados, ranuras), Demasa (Humanes, profesional), CTRL X e Ideatica (CNC para maquetas y diseño), Muñoz Cuenca (cinco ejes) | Cubomural: lista de mecanizados y "aunque no compres los tableros con nosotros" | Lista de mecanizados con foto [V servicios]; precio por taladro de bisagra [confirmar] (en EE. UU. se publica por agujero: Custom MDF, 4,50 $ [V `competencia.md`]) |

Hueco [I]: el canteado de formas y de macizo casi nadie lo nombra en Madrid. Va como bloque dentro de la página de corte.

---

## 10. Preguntas que se hace la gente

Sacadas de las FAQ de las páginas que salen arriba, de foros y de reseñas [V la fuente; I que sean las de Google].

**Corte**
- ¿Cuánto cuesta cortar un tablero? (Semasa, Madera Fina, Brico-todo)
- ¿Puedo llevar mis propios tableros? (Cubomural; queja en reseña de Tableros Martínez: "no me lo cortan porque no lo he comprado aquí")
- ¿Leroy Merlin corta gratis? ¿Hay medida mínima? (Forocoches: "gratis, pero solo cortes rectos", "23 × 23")
- ¿Queda bien el corte de melamina? (Forocoches: "si vas a cortar melaminado prepárate, están lejos de ser cortes perfectos")
- ¿Qué pasa si me equivoco al medir? (Madera Fina, Ferrenova)
- ¿Hacéis agujeros para bisagras? ¿Canteáis? (Cubomural)
- ¿Cuánto se tarda? (Madera Fina 15–18 días; Maderas y Chapas 24/48 h; Brico-todo al momento)

**Encimeras**
- ¿Cuánto cuesta una encimera instalada? ¿Y el metro lineal? (Encimeria, Chic & Decó, Cronoshare)
- ¿Qué necesitáis para darme precio? (Encimeria)
- ¿Tenéis que venir a medir? (Encimeria)
- ¿Se puede cambiar la encimera sin cambiar los muebles? (Encimeria, Kitchenmania)
- ¿Laminada, madera o compacto? ¿Aguanta la madera junto al fregadero? (IKEA, Sólo Arquitectura)
- ¿Es lo mismo HPL que compacto? (Madera Fina)

**Otros**
- ¿Cómo mido el cubrerradiador? (MADECO, MEGA)
- ¿Qué incluye el precio de la puerta instalada? (MEGA, Puertas Sarmiento)

Cada página de MEGA debería responder las suyas en 3–5 preguntas con respuesta corta [I].

---

## 11. Huecos donde MEGA puede ganar, por orden [I]

| # | Hueco | Por qué es un hueco | Qué hace falta del negocio |
|---|---|---|---|
| 1 | **Encimera de madera, laminado o compacto cortada a medida, con huecos**, para recoger, entregar o instalar | La primera página la ocupan los marmolistas; Leroy no corta macizas; Obramat no corta tablero; El Corte Maderero no da detalle | Materiales, si hacen huecos de placa y fregadero, precio por metro y por hueco, plazo, si instalan |
| 2 | **"Te cortamos tu tablero o tu encimera aunque no la compraras aquí"** | Leroy, Bauhaus y BricoCentro no lo hacen; Brico-todo recibe reseñas por hacerlo | Sí o no, tarifa, límites de grosor y material |
| 3 | **Corte en Vallecas con reglas, plazo y precio claros** | Los dos vecinos (Muñoz Cuenca y El Corte Maderero) no publican nada de eso | Cuántas piezas entran en el corte gratis, plazo habitual, pieza mínima |
| 4 | **Canteado de formas y de macizo, y mecanizado de bisagras** | Casi nadie lo nombra; Leroy cantea solo en tienda | Precio por metro de canto y por taladro |
| 5 | **Compacto Abet cortado y canteado** | En Madrid salen industriales o distribuidores que no cortan | Si siguen con Abet, formatos, precio |
| 6 | **Frentes e interiores en kit para montar tú** | Las webs de armarios venden el armario instalado | Precio del kit y qué incluye |

Prioridad de páginas nuevas o rehechas [I]: encimeras (nueva) → corte y canteado (rehacer) → compacto → frentes e
interiores en kit. Puertas lacadas y cubrerradiadores: mantener el contenido y aligerar la página.

## 12. Lo que toda página de producto de MEGA necesita para competir [I, sobre lo visto arriba]

1. Título con producto + material + "Madrid (Vallecas)".
2. Un precio "desde" o una tarifa, con IVA dicho claro. Lo hacen IKEA, Obramat, Huertas, Brico-todo y la propia MEGA en puertas.
3. "Qué necesitamos para darte precio" en una línea, y un formulario que lo pida en ese orden.
4. Adjuntar foto, croquis o Excel (Semasa, El Corte Maderero, Encimeria).
5. WhatsApp además del teléfono [confirmar el número 660 079 491].
6. Plazo habitual y qué pasa si te equivocas al medir (Madera Fina lo explica sin rodeos).
7. Fotos reales del taller y de trabajos terminados, sin marca de agua.
8. 3–5 preguntas frecuentes con las dudas de §10.
9. Dirección, horario único y cómo llegar, igual que en la ficha de Google.

## Preguntas nuevas para el negocio (añadir a `negocio.md`)

1. ¿Cortáis tableros o encimeras que el cliente no ha comprado en MEGA? ¿Con qué tarifa?
2. ¿Hacéis huecos de placa y fregadero en encimeras? ¿Cortáis encimeras macizas? ¿Instaláis?
3. "Corte gratis a escuadra para un número limitado de piezas": ¿cuántas piezas? ¿Qué cuesta a partir de ahí?
4. Plazo habitual de un pedido de corte y canteado. Pieza mínima que cortáis.
5. Precio por metro de canteado (PVC, ABS, macizo) y por taladro de bisagra.
6. ¿Seguís trabajando compacto Abet? ¿En qué formatos y colores?
7. ¿Vendéis frentes e interiores en kit a particulares? ¿Con qué precio?
8. ¿Siguen vigentes los precios de puertas lacadas (desde 182 € en block / 243 € instalada)?

## Bloqueos y lo que queda para otra vuelta

- Google Suggest bloqueado por el proxy (403). Para tener el autocompletado real hace falta permitir
  `suggestqueries.google.com` en el entorno o mirarlo a mano en un navegador.
- Sin volúmenes de búsqueda. Con acceso a Search Console de megasl.com se vería qué búsquedas ya traen visitas
  (ver `pendiente.md` §1).
- No he visto la página de resultados de Google real (mapa, anuncios, "otras preguntas"). Para la parte local, lo
  que decide es la ficha de Google Maps (`competencia.md` §4.2).

## Fuentes principales (consultadas el 28-11-2026)

- Encimeria: https://encimeria.com/
- Obramat, encimeras a medida: https://www.obramat.es/sobre-obramat/servicios-profesionales/encimeras-de-cocina-a-medida · FAQ (sin corte de tableros): https://www.obramat.es/sobre-obramat/preguntas-frecuentes/informacion-general · madera maciza: https://www.obramat.es/cocinas/encimeras-de-cocina/encimeras-de-madera-maciza
- Bricomart pasa a Obramat (nov-2022): https://www.europapress.es/economia/noticia-bricomart-empresa-distribucion-materiales-construccion-pasa-llamarse-obramat-20221107102338.html
- Leroy Merlin: configurador de encimeras https://amedida.leroymerlin.es/encimeras-laminadas-a-medida · corte de encimera https://www.leroymerlin.es/servicios/servicios-de-encimera/servicio-de-corte-de-encimera.html · medición e instalación https://www.leroymerlin.es/servicios/servicios-de-encimera/medicion-para-instalacion-de-encimera-de-madera-laminada.html · corte de madera https://www.leroymerlin.es/servicios/servicio-de-corte-de-madera.html · encimeras de madera maciza https://www.leroymerlin.es/productos/cocinas/encimeras-de-cocina/encimeras-de-madera-maciza/
- IKEA, laminadas a medida: https://www.ikea.com/es/es/cat/encimeras-laminadas-medida-700427
- Bauhaus, corte: https://www.bauhaus.es/servicios/corte-de-madera
- encimerasamedida.com: https://encimerasamedida.com/ · Mundoencimera: https://www.mundoencimera.com/ · Kitchenmania: https://kitchenmania.es/
- El Corte Maderero: https://elcortemaderero.es/cocinas/encimeras-de-cocina-madrid · https://elcortemaderero.es/tableros-a-medida-madrid
- Tableros Huertas: https://www.tableroshuertas.es/huertas_cortetableros.htm · https://www.tableroshuertas.es/huertas_canteadotableros.htm
- Brico-todo: http://www.bricotodo.com/tablerosamedida.htm · ficha de Maps (Data as of 2026-11-05) https://www.google.com/maps/place?q=place_id:ChIJqdImbrcoQg0RjOgi8IXoZsw
- Semasa: https://semasamaderas.com/corte-de-tableros-a-medida/ · Cubomural: https://www.cubomural.com/servicio-de-corte-de-tableros
- Madera Fina: https://maderafina.es/tableros · https://maderafina.es/dudas-corte-tableros-a-medida · HPL https://maderafina.es/categoria-producto/tablero-hpl-a-medida
- Maderas Pérez: https://www.maderas-perez.es/ · Maderas y Chapas: https://maderasychapas.net/cortes-a-medida/
- Brico Markt (encimeras de madera): https://brico.com/encimeras-de-madera · Evasar (formica): https://www.tiendaevasar.com/es/65-encimeras-de-cocina · Tu Trocito: https://www.tutrocito.com/producto/encimera-laminada-compacta
- Guías de precio: https://www.chicanddeco.com/precio-encimera-cocina · https://www.cronoshare.com/cuanto-cuesta/instalar-encimera-cocina · https://www.cronoshare.com/cuanto-cuesta/encimera-madera
- Compacto: https://www.hguillen.com/laminados-hpl-y-compactos-hpl-formica · https://es.abetlaminati.com/ · https://www.casacurino.com/encimeras
- Puertas: https://www.megasl.com/ofertas/puertas-lacadas-en-blanco/ · https://puertassarmiento.com/precio-de-puertas-de-interior-colocadas · https://www.puertasdelamarina.com/puertas/interior/blancas
- Cubrerradiadores: https://www.megasl.com/productos/cubreradiadores · https://www.portobellostreet.es/c/varios/cubre-radiadores · https://www.maderaydecoracion.com/cubreradiadores-a-medida
- Armarios: https://armarioslolamados.es/ · https://www.cajonerasfama.es/web/catalogo/frentes-de-armario-empotrados · https://carpinteriamedidamadrid.com/servicios/armarios-empotrados-a-medida · https://ikonohenares.es/precios-armarios
- Escaleras: https://www.worldstairs.com/ · https://escalerasdemaderaevasar.es/
- Foros: https://forocoches.com/foro/showthread.php?t=6275705 · https://www.soloarquitectura.com/foros/threads/encimera-de-madera-maciza-o-de-bambu.120248/page-3 · ficha de Maps de Tableros Martínez https://www.google.com/maps/place?q=place_id:ChIJ2Rlqt6ktQg0R7gFgwjawl1M
- megasl.com: https://www.megasl.com/productos/ · https://www.megasl.com/contacto · https://www.megasl.com/productos/tableros/tablero-compacto/
