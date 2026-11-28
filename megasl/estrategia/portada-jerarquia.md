# Portada de megasl.com: jerarquía de la información

Arquitecto · 28-11-2026. Responde a Daniel: «El número de teléfono y la dirección no van ahí. ¿Estás siguiendo
direcciones de algún tipo de estrategias de desarrollo web y UX/UI?».
**Sí, y aquí están.** Cada decisión cita su fuente (tabla al final). Base visual: dirección A (el canto del
tablero) arriba y la estantería de C como segunda pantalla (`diseno/salto/A` y `C`). Textos: `contenido/textos/portada.md`
y `comun.md`. Estructura: `mapa-web.md` §4.1 y §5 (actualizados con este documento).

---

## 0. Las seis decisiones

1. **Teléfono, dirección y horario salen de la primera pantalla y de la cabecera de escritorio.** Van al pie de
   todas las páginas, a `/contacto/` y al JSON-LD (datos estructurados). Quien llega desde la ficha de Google ya
   los ha visto allí; a la web viene a saber qué hace MEGA y cómo pedir precio [F4, F11, F12].
2. **Primera pantalla = nombre + qué hacemos + dónde + una sola acción («Pide precio»).** Sin cifras ni
   preguntas [F1, F2].
3. **La segunda pantalla es la estantería**: todas las líneas de producto a la vista, cada una con su dato real
   y su enlace. Es lo que más necesita quien no conoce el almacén [F6, F7].
4. **El menú se ve en escritorio.** A no tenía menú, y esconderlo reduce casi a la mitad lo que se encuentra
   [F1, F8].
5. **La portada tiene 5 bloques, no 8.** Las preguntas, «Dónde estamos» y «Quién te atiende» se quitan o se
   juntan con otros bloques (§4). Así lo pide `gusto-daniel.md` («portada corta», «ni bloques de preguntas ni de
   quiénes somos de manual») y lo confirma F1 (principio 5: sencilla).
6. **En la portada solo hay una acción grande: «Pide precio».** Cada balda de la estantería lleva al recorrido de
   su producto (§5).

---

## 1. Quién llega a la portada y qué necesita en 5 segundos

Casi todas las búsquedas de producto («corte de tableros a medida madrid», «encimera madera maciza a medida»)
entran por la página de ese producto, no por la portada [F1: el usuario no siempre entra por la portada]. A la
portada llegan sobre todo estos cuatro:

| Quién | Cómo llega | Qué trae ya | Qué necesita en 5 s |
|---|---|---|---|
| **Le han hablado de MEGA** o es cliente antiguo | Busca «maderas eugenio garcía madrid» [`busquedas.md` §0.1] o escribe megasl.com | Nombre; a veces la dirección | Confirmar que es el sitio («Maderas Eugenio García, Vallecas») y ver qué hacen además de lo que conoce |
| **Viene de la ficha de Google** (botón «Sitio web») | Maps o el panel de Google, tras «maderas vallecas», «almacén de madera cerca de mí» | **Dirección, teléfono, horario y reseñas: Google se los acaba de enseñar** [F11, F12] | Lo que la ficha no dice: qué hacen, qué cuesta y cómo se pide |
| **Profesional** (carpintero, montador) | Marca o recomendación de otro del oficio | Sabe qué es un despiece | «¿Me cogéis el despiece en archivo, cantos de formas y mecanizado?» [`clientes.md` §2-A] |
| **Particular que compara almacenes** | «almacen de maderas madrid», «tienda maderas vallecas» | Nada | Qué es, si le sirve para lo suyo (cortar o encargar) y precio orientativo [`clientes.md` §2-B y C] |

Lo que los cuatro buscan en esos 5 segundos es lo mismo: **quién eres, qué haces, dónde estás (en una palabra:
Vallecas) y por dónde empiezo** [F1, principio 2 y 4.2]. El teléfono no está en esa lista. Hace falta, pero en su
sitio (§3).

---

## 2. La portada bloque a bloque

Orden igual en escritorio y móvil. Lo que cambia en móvil va en la última columna.

### Bloque 1 · Primera pantalla: quién, qué y por dónde empezar

| | |
|---|---|
| **Para qué** | Responder en un vistazo «quién es, qué hace, dónde» y dar un punto de partida [F1, 2.1, 2.2 y 4.2] |
| **Contiene** | 1) **H1 visual: `Maderas Eugenio García`**, grande y arriba a la izquierda, como en A. El nombre solo no dice qué hacéis, así que va acompañado de una frase [F1, 2.2]. 2) **La frase** (texto de A, `diseno/salto/A/nota.md` §2): `Tablero de 2440 × 1220, cortado y canteado a la medida que traigas, en Puente de Vallecas desde 1989.` Debajo, la segunda mitad de la entradilla del redactor, para que se vean los dos caminos: `O te hacemos la encimera, las puertas o el cubrerradiador.` 3) **Una acción:** botón `Pide precio` (a `/presupuesto/`) y debajo, en pequeño, `Una foto o un boceto a mano nos valen para empezar.` (portada.md §1). Como segunda opción, un enlace de texto, `Escríbenos por WhatsApp`, más discreto que el botón. 4) **Foto del material** a sangre (A): informativa, no decorativa [F1, 2.x; F7 «imagen propia»]. En producción, foto vuestra `[confirmar]` |
| **Lo que se quita respecto a A** | La dirección y el teléfono. En su lugar va el botón. |
| **Regla de pantalla** | La foto no ocupa toda la altura: el primer filete de la estantería tiene que asomar por abajo, para que se vea que hay más página [F1, 3.1: el ejemplo de la foto a sangre de US Steel; F3] |
| **Móvil (390)** | Nombre en dos líneas, la frase y el botón `Pide precio` a todo el ancho **dentro de la primera pantalla**; la foto, recortada en vertical, debajo. En la captura de A, el sitio del botón lo ocupaban la dirección y el teléfono |
| **Movimiento** | El de A (la luz que llega a la foto) está bien porque el texto se ve desde el primer momento. Nada animado en el nombre ni en la frase [F1, 5.2 y 5.3] |

### Bloque 2 · La estantería: todo lo que hacemos, con su dato

| | |
|---|---|
| **Para qué** | Que quien no conoce MEGA vea todo lo que hace y no dé por hecho que algo falta [F6]. Sirve de navegación por producto [F1, 3 y 4.3] y se lee de un barrido, por titulares [F9] |
| **Contiene** | Baldas de C, cada una un enlace grande que **empieza por la palabra clave** [F2, guía 7], con el dato real al lado. Dos grupos con los títulos aprobados (portada.md §3), en una sola línea cada uno: |
| | **Lo montas tú** · `Corte y canteado` (corte a escuadra gratis para pocas piezas `[confirmar nº]`) → `/corte-de-tableros/` · `Tablero` (2440 × 1220, melamina blanca desde 29,99 € en 10 mm, con IVA `[confirmar vigencia]`) → `/corte-de-tableros/#precios` · `Mecanizado` (bisagras, canales, ingletes; cantos de formas y macizo hasta 15 mm) → `/corte-de-tableros/#taller` |
| | **Te lo hacemos** · `Encimeras` (madera maciza, laminada o compacto `[confirmar materiales]`) → `/encimeras/` · `Puertas lacadas` (23 modelos, desde 182 € + IVA, a partir de 5 `[confirmar vigencia]`) → `/puertas-lacadas/` · `Cubrerradiadores` (10 modelos en madera o lacados) → `/cubrerradiadores/` · `Armarios` (en nuestra web de armarios ↗) → armariosmadrid.online |
| **Correcciones a C** | «Encimeras: de cocina, a la medida del hueco» se cambia: la encimera se busca también para baño, lavadora y escritorio [`busquedas.md` §0.1]. «Cantos» deja de ser balda propia y pasa a ser el dato de `Mecanizado`: lleva a la misma página que el corte y repetirlo diluye la estantería |
| **Acción** | Cada balda entera es el enlace (zona de toque igual a lo que se ve [F7]). No hay botón por balda |
| **Móvil** | Lista a todo el ancho: la palabra arriba, el dato debajo y el filete entre baldas. 7 baldas caben en unas 1,5 pantallas |

### Bloque 3 · Para profesionales

| | |
|---|---|
| **Para qué** | El segmento A tiene una pregunta distinta y es cliente que repite [`clientes.md` §2-A]. Llamar a cada público por su nombre ayuda a que encuentre su acción [F1, 4.1, ejemplo «For Job Seekers / For Businesses»] |
| **Contiene** | H2 `¿Eres carpintero o montador?` y el texto aprobado (portada.md §4), en 2–3 líneas: despiece en Excel, CSV, PDF o foto; programa de optimización; formas y macizo hasta 15 mm; mecanizado; «te damos el plazo con el precio» |
| **Acción** | Enlace `Mándanos tu despiece` → `/corte-de-tableros/?profesional=1#pide-precio` (casilla «Soy profesional» ya marcada) |
| **Forma** | Una franja de texto, sin tarjeta ni icono |

### Bloque 4 · La gente y lo que dicen de ella

| | |
|---|---|
| **Para qué** | Dar confianza junto a la acción, con la prueba que tiene MEGA: gente con nombre que cumple plazos, monta limpio y a buen precio [`product-marketing.md`, Proof Points]. Cuantas más reseñas y mejor nota, más se muestra el negocio en Google; enlazarlas ayuda [F11] |
| **Contiene** | Una foto documental del taller con Santiago y Eugenio trabajando `[confirmar permiso, pregunta 15]`, en la línea de Cumella y Union Boulangerie (`gusto-daniel.md`). Al lado, **una** reseña literal, la que nombra a Santiago (portada.md §5), y `4,3 sobre 5 en Google, con 54 reseñas` `[confirmar cifra]` con enlace a la ficha. Una frase del bloque «Quién te atiende» (portada.md §6): «quien te atiende en el mostrador es quien después corta tu tablero» `[confirmar]` |
| **Sin permiso** | Sin foto de personas: foto del taller y la reseña. Sin permiso para la reseña: el bloque se quita entero (no se inventa prueba) |
| **Acción** | `Leer las reseñas en Google` ↗ |

### Bloque 5 · Cierre

| | |
|---|---|
| **Para qué** | Repetir la acción principal cuando se llega al final [skill `cro`: repetir la acción donde se decide] |
| **Contiene** | H2 `Dinos qué necesitas y le damos forma` (el H1 que propuso el redactor, portada.md §1, recolocado aquí: como invitación final funciona mejor que como titular, porque no dice qué es MEGA [F1, 2.2]) y una línea: `Una foto, un boceto o unas medidas apuntadas nos valen.` |
| **Acción** | Botón `Pide precio` y enlace `Escríbenos por WhatsApp`. **Sin teléfono:** el teléfono está justo debajo, en el pie |

---

## 3. Cabecera y pie

### Cabecera (todas las páginas)

| | Escritorio | Móvil |
|---|---|---|
| Izquierda | Nombre / logo `Maderas Eugenio García`, enlace a la portada [F1, 1.1 y 2.1] | Igual |
| Centro-derecha | **Menú visible**: Corte de tablero · Encimeras · Puertas lacadas · Cubrerradiadores · Armarios ↗ · Contacto. Productos como primer nivel [F8, F6: menú con las categorías a la vista]. «Contacto», el último por la derecha: es donde la gente lo busca [F4] | Botón con la palabra `Menú` (la palabra se entiende mejor que el icono de tres rayas [F10]). Dentro del menú: los productos primero; al final, `915 510 262` (enlace que llama), WhatsApp, dirección (abre Maps) y horario `[confirmar]` |
| Derecha | Botón `Pide precio` | Botón `Pide precio`, pequeño, al lado de `Menú` |
| **Sin** | Teléfono, email ni dirección (lo que C ponía arriba) | Teléfono suelto en la barra |

En la portada, la cabecera no se queda fija al bajar. En las páginas de producto, la barra fija de abajo
(`Pide precio` · `Llamar`) sigue como dice `recorridos.md`: allí la persona ya está decidiendo y llamar es una
forma de pedir.

### Pie (todas las páginas): aquí van los datos de contacto

| Columna | Contenido |
|---|---|
| **Ven al almacén** | `Calle Mendívil 24, 28038 Madrid (Puente de Vallecas)` → Google Maps · `Metro Puente de Vallecas, bus 141, al lado de la M-30` · horario único `[confirmar]`, o mientras tanto `Llámanos antes de venir` · cita previa `[confirmar]` |
| **Habla con nosotros** | `915 510 262` (enlace que llama) · WhatsApp `[confirmar número]` · `megasl@megasl.com` · `Pide precio` |
| **Lo que hacemos** | Los enlaces de producto y `Armarios a medida (armariosmadrid.online)` |
| **Legal** | Aviso legal · Privacidad · Cookies (si hay) |
| Última línea | `Maderas Eugenio García SL · CIF B79302261` |

**Por qué el contacto va en el pie y en `/contacto/`, y no arriba:**
1. Quien busca el contacto mira arriba a la derecha (enlace «Contacto» en el menú) o va directo al pie [F4, F5].
   Las dos cosas se cumplen sin poner el número en la primera pantalla.
2. Lo que Google pide para el SEO local (posicionarse en las búsquedas de la zona) es que nombre, dirección y
   teléfono sean **exactos, completos e iguales** en todas partes: ficha de Google, web y directorios [F11, F12].
   El pie de todas las páginas, `/contacto/` y el JSON-LD `LocalBusiness` del layout [F13] lo cumplen. El puesto
   en Google depende de relevancia, distancia y prominencia, no de dónde va el teléfono en la web [F11].
3. Quien busca en el móvil «cerca de mí» encuentra dirección, horario y cómo llegar en la propia ficha de Google
   (son lo que más buscan [F14]), y la mitad o más va a la tienda en un día [F14, F15]. Por eso la ficha tiene que
   estar al día (horario único, pregunta 9 de `negocio.md`) y la web tiene que contar lo que la ficha no cuenta.
4. NN/g recomienda poner el contacto en la portada solo si quieres que la gente llame **antes** de mirar la web
   [F3, guía de contacto]. MEGA quiere lo contrario: que el pedido llegue con medidas y foto (`recorridos.md`). El
   teléfono queda a un toque, pero no compite con «Pide precio».

---

## 4. Qué NO va en la portada y por qué

| Fuera | Por qué | Dónde va |
|---|---|---|
| Teléfono, dirección y email en la primera pantalla o en la cabecera de escritorio | §3. Compiten con la acción principal, que es mandar medidas o foto [F1, 4.2: «si todo destaca, nada destaca»] | Pie, `/contacto/`, menú del móvil, JSON-LD |
| Bloque «Antes de venir» (6 preguntas) | `gusto-daniel.md`: nada de bloques de preguntas de manual. Además, cada respuesta es de un producto concreto | Corte gratis, cantos y precio de tablero: `/corte-de-tableros/`. «¿Y si no sé medir?»: en cada formulario. «¿Cómo me lo llevo?» y la cita previa: `/contacto/` |
| Bloque «Dónde estamos» | Repite el pie, que está justo debajo | Pie y `/contacto/` |
| Bloque «Quién te atiende» suelto | Bloque de «quiénes somos» de manual (`gusto-daniel.md`) | Una frase dentro del bloque 4; la historia completa en `/quienes-somos/` (F2) |
| Herramientas (plano de corte en vivo, encimera en L con cotas) | A Daniel le gustan dentro de las páginas de producto, no como reclamo de portada (`gusto-daniel.md`). Además, NN/g pide pocas animaciones en la portada [F1, 5.2] | `/corte-de-tableros/` y `/encimeras/` |
| Carrusel de fotos | Rara vez se usa bien (Baymard: el 75 % de las webs que estudia los usa mal [F7]). Lo que se mueve se toma por anuncio [F1, 5.2] | — |
| Tira de cifras («35 años», «1.500+», «98 %») | Sin verificar (`negocio.md`) y patrón de plantilla (`referencias-diseno.md` §4) | — |
| Buscador | NN/g lo pide en webs grandes [F2, guía 5]; aquí hay unas 10 páginas y el menú las enseña todas | — |
| Mapa incrustado | Pesa, mete cookies de terceros y la dirección ya abre Maps | Enlace en el pie y en `/contacto/` |
| Formulario en la portada | Cada producto pide datos distintos (`recorridos.md`); un formulario genérico pediría de menos o de más | `/presupuesto/` y el formulario de cada página |
| Ventanas emergentes | Solo se justifica una si la ley obliga, como el aviso de cookies [F1, 5.3]. Se usa analítica sin cookies para no necesitarlo | — |

---

## 5. De la portada a cada recorrido

| Desde la portada | Llega a | Qué ya viene marcado | Recorrido |
|---|---|---|---|
| `Pide precio` (bloques 1 y 5, cabecera) | `/presupuesto/` | Nada: pregunta «¿Qué necesitas?» con una tarjeta por producto | `recorridos.md` §1 |
| Balda `Corte y canteado` | `/corte-de-tableros/` | — | §3 |
| Balda `Tablero` / `Mecanizado` | `/corte-de-tableros/#precios` / `#taller` | — | §3 |
| `Mándanos tu despiece` (bloque 3) | `/corte-de-tableros/?profesional=1#pide-precio` | «Soy profesional» | §3, entrada A (archivo) |
| Balda `Encimeras` | `/encimeras/` | — | §2 |
| Balda `Puertas lacadas` | `/puertas-lacadas/` (en la demo, la página actual) | — | §5 |
| Balda `Cubrerradiadores` | `/cubrerradiadores/` | — | §4 |
| Balda `Armarios` ↗ | armariosmadrid.online/presupuesto-armarios-a-medida-madrid/?utm_source=megasl.com&utm_medium=referral | — | §6 |
| `Escríbenos por WhatsApp` | WhatsApp con `Hola, os escribo desde megasl.com.` | Origen: portada | Atención directa, sin formulario |

Como mucho, dos toques desde la portada hasta el formulario de cualquier producto: la balda y luego «Pide precio»
o el ancla `#pide-precio`, o bien «Pide precio» y luego la tarjeta del producto.

---

## 6. Esquemas

### Escritorio (1440)

```
┌────────────────────────────────────────────────────────────────────────────────────────┐
│ Maderas Eugenio García    Corte de tablero  Encimeras  Puertas lacadas  Cubrerradiadores│
│                           Armarios↗  Contacto                          [ Pide precio ] │
├────────────────────────────────────────────────────────────────────────────────────────┤
│                                                                                        │
│  MADERAS                                   Tablero de 2440 × 1220, cortado y canteado  │ ← 1. Primera pantalla
│  EUGENIO GARCÍA            (H1, grande)    a la medida que traigas, en Puente de       │
│                                            Vallecas desde 1989. O te hacemos la        │
│                                            encimera, las puertas o el cubrerradiador.  │
│                                            [ Pide precio ]  Escríbenos por WhatsApp    │
│                                            Una foto o un boceto a mano nos valen.      │
│ ┌────────────────────────────────────────────────────────────────────────────────────┐ │
│ │                 FOTO: tablero visto de canto (a sangre, ~55 % del alto)            │ │
│ └────────────────────────────────────────────────────────────────────────────────────┘ │
│ ─ Lo montas tú ───────────────────────────────────────────────── (asoma: hay más) ───  │
├────────────────────────────────────────────────────────────────────────────────────────┤
│  Corte y canteado ............................. corte a escuadra gratis, pocas piezas │ ← 2. Estantería
│  Tablero ...................................... 2440 × 1220 · melamina desde 29,99 € │
│  Mecanizado ................................... bisagras, canales, formas, macizo 15 │
│ ─ Te lo hacemos ─────────────────────────────────────────────────────────────────────  │
│  Encimeras .................................... madera maciza, laminada o compacto   │
│  Puertas lacadas .............................. 23 modelos · desde 182 € + IVA       │
│  Cubrerradiadores ............................. 10 modelos, madera o lacados         │
│  Armarios ↗ ................................... en nuestra web de armarios           │
├────────────────────────────────────────────────────────────────────────────────────────┤
│  ¿Eres carpintero o montador?   Despiece en Excel, CSV, PDF o foto. Formas y macizo    │ ← 3. Profesionales
│                                 hasta 15 mm. Mecanizado.   Mándanos tu despiece        │
├────────────────────────────────────────────────────────────────────────────────────────┤
│ ┌───────────────────────────────┐   «Los operarios, con Santiago a la cabeza…»         │ ← 4. La gente
│ │ FOTO: Santiago y Eugenio en   │   Reseña de Google, mayo de 2026                     │
│ │ el taller [confirmar]         │   4,3 sobre 5, 54 reseñas · Leer las reseñas ↗       │
│ └───────────────────────────────┘                                                      │
├────────────────────────────────────────────────────────────────────────────────────────┤
│  Dinos qué necesitas y le damos forma.     [ Pide precio ]  Escríbenos por WhatsApp    │ ← 5. Cierre
╞════════════════════════════════════════════════════════════════════════════════════════╡
│ Ven al almacén           Habla con nosotros      Lo que hacemos         Legal          │ ← Pie (contacto)
│ Calle Mendívil 24        915 510 262             Corte de tablero       Aviso legal    │
│ 28038 Madrid · Maps      WhatsApp                Encimeras …            Privacidad     │
│ Metro P. de Vallecas,    megasl@megasl.com       Armarios ↗                            │
│ bus 141, M-30            Pide precio                                                   │
│ Horario [confirmar]                                                                    │
│ Maderas Eugenio García SL · CIF B79302261                                              │
└────────────────────────────────────────────────────────────────────────────────────────┘
```

### Móvil (390)

```
┌──────────────────────────────────┐
│ Maderas Eugenio García           │
│          [Pide precio] [ Menú ]  │
├──────────────────────────────────┤
│ MADERAS                          │ ← 1. Primera pantalla
│ EUGENIO GARCÍA                   │   (todo esto antes de
│                                  │    deslizar)
│ Tablero de 2440 × 1220, cortado  │
│ y canteado a la medida que       │
│ traigas, en Puente de Vallecas   │
│ desde 1989. O te hacemos la      │
│ encimera, las puertas o el       │
│ cubrerradiador.                  │
│ [        Pide precio           ] │
│ Una foto o un boceto nos valen.  │
│ Escríbenos por WhatsApp          │
│ ┌──────────────────────────────┐ │
│ │ FOTO canto (vertical)        │ │
│ └──────────────────────────────┘ │
├──────────────────────────────────┤
│ Lo montas tú                     │ ← 2. Estantería
│ Corte y canteado               › │
│   corte a escuadra gratis…       │
│ ──────────────────────────────── │
│ Tablero                        › │
│   2440 × 1220 · desde 29,99 €    │
│ ──────────────────────────────── │
│ Mecanizado                     › │
│ Te lo hacemos                    │
│ Encimeras · Puertas lacadas ·    │
│ Cubrerradiadores · Armarios ↗    │
│ (una balda cada uno)             │
├──────────────────────────────────┤
│ ¿Eres carpintero o montador?     │ ← 3
│ … Mándanos tu despiece         › │
├──────────────────────────────────┤
│ FOTO taller · reseña · 4,3 ↗     │ ← 4
├──────────────────────────────────┤
│ Dinos qué necesitas y le damos   │ ← 5
│ forma. [     Pide precio      ]  │
╞══════════════════════════════════╡
│ Ven al almacén                   │ ← Pie
│ Calle Mendívil 24 (Maps)         │
│ Metro, bus 141 · Horario [conf.] │
│ 915 510 262 (llama) · WhatsApp   │
│ Lo que hacemos · Legal · CIF     │
└──────────────────────────────────┘

Menú abierto: Corte de tablero · Encimeras · Puertas lacadas · Cubrerradiadores ·
Armarios ↗ · Contacto ─── 915 510 262 · WhatsApp · Calle Mendívil 24 · Horario
```

---

## 7. Lo que queda `[confirmar]` y lo que cambia en otros ficheros

- Del negocio: fotos (material, taller, personas), permiso para reseñas y nombres, horario único y cita previa,
  número de WhatsApp, vigencia de precios, nº de piezas del corte gratis, materiales de encimera.
- **Redactor** (`contenido/textos/portada.md` y `comun.md`): el H1 pasa a ser el nombre y la frase de A; «Dinos qué
  necesitas…» pasa al cierre; quitar los bloques 2, 6 y 7 de la portada y repartir su contenido según §4; en el
  móvil, la cabecera lleva `Pide precio` · `Menú` en vez de `WhatsApp` · `Menú`; el pie lleva la columna
  «Ven al almacén».
- **Diseño** (A y C): quitar dirección y teléfono de la primera pantalla de A y poner el botón; añadir el menú
  visible; dejar que asome la estantería; en C, quitar la barra de contacto de arriba.
- `mapa-web.md` §4.1 y §5.1: actualizados con este documento.

---

## Fuentes (consultadas el 28-11-2026)

| # | Fuente | Qué se usa |
|---|---|---|
| F1 | NN/g, «Homepage Design: 5 Fundamental Principles», 15-03-2024. https://www.nngroup.com/articles/homepage-design-principles/ | 1.1 logo enlazado; 2.1 nombre arriba a la izquierda; 2.2 frase que diga qué haces; 3.1 lo importante antes del pliegue y señal de que hay más (el ejemplo de US Steel); 4.1 enlaces descriptivos y por público; 4.2 jerarquía («si todo destaca, nada destaca»); 4.3 navegación visible; 5.2 y 5.3 poco movimiento, texto visible al instante, sin emergentes salvo obligación legal |
| F2 | NN/g, «Top 10 Guidelines for Homepage Usability», 12-05-2002. https://www.nngroup.com/articles/top-ten-guidelines-for-homepage-usability | Puntos de partida para las 1–4 tareas principales; enlaces que empiezan por la palabra clave; buscador para webs grandes |
| F3 | NN/g, «113 Design Guidelines for Homepage Usability», 31-10-2001. https://www.nngroup.com/articles/113-design-guidelines-homepage-usability/ | Enlace «Contacto» en la portada; el teléfono en la propia portada solo si quieres que llamen antes de leer la web; señal visual de contenido bajo el pliegue |
| F4 | NN/g, «'Contact Us' Page Guidelines», 18-08-2019. https://www.nngroup.com/articles/contact-us-pages/ | La gente busca el contacto arriba a la derecha o en el pie; la página de contacto lleva teléfono, dirección enlazada al mapa y horario |
| F5 | NN/g, «Web Page Footers 101», 24-02-2019. https://www.nngroup.com/articles/footers | La gente va directa al pie a buscar el contacto; ponerlo siempre ahí |
| F6 | Baymard, «Ecommerce Homepage UX: Can Users Infer the Breadth of Your Product Catalog?», actualizado el 10-04-2025. https://baymard.com/research-articles/inferring-product-catalog-from-homepage | Si no ve el tipo de producto, el usuario da por hecho que no lo hay; en móvil depende aún más de la portada |
| F7 | Baymard, «The Current State of Homepage UX», 13-07-2021. https://baymard.com/research-articles/ecommerce-homepage-ux | Imagen propia, carruseles (75 % mal hechos), zona de toque igual a la visible |
| F8 | NN/g, «Hamburger Menus and Hidden Navigation Hurt UX Metrics», 26-06-2016. https://www.nngroup.com/articles/hamburger-menus/ | Esconder el menú reduce casi a la mitad lo que se encuentra, sobre todo en escritorio |
| F9 | NN/g, «The Layer-Cake Pattern of Scanning Content on the Web», 04-08-2019. https://www.nngroup.com/articles/layer-cake-pattern-scanning | Con titulares claros se lee por capas: la estantería son titulares con su dato |
| F10 | NN/g, «Basic Patterns for Mobile Navigation», 15-11-2015. https://www.nngroup.com/articles/mobile-navigation-patterns | La palabra «Menú» funciona algo mejor que el icono; pocos destinos permiten navegación visible |
| F11 | Google, Ayuda de Perfil de Empresa, «Consejos para mejorar tu posicionamiento local». https://support.google.com/business/answer/7091 | Información completa y exacta; posición por relevancia, distancia y prominencia; las reseñas ayudan |
| F12 | Google, «Directrices para representar tu empresa en Google». https://support.google.com/business/answer/3038177 · y requisitos de la ficha https://support.google.com/business/answer/13763036 | Nombre como en el rótulo; un solo perfil; un solo teléfono y web de referencia |
| F13 | Google Search Central, «Local Business structured data». https://developers.google.com/search/docs/appearance/structured-data/local-business · «Site names», 10-12-2025, https://developers.google.com/search/docs/appearance/site-names | `LocalBusiness` con nombre, dirección, teléfono y horario; `WebSite` con el nombre del sitio en la portada |
| F14 | Google/Ipsos, «Understanding Consumers' Local Search Behavior», mayo de 2014. https://storage.googleapis.com/twg-content/documents/how-advertisers-can-extend-their-relevance-with-search_research-studies.pdf | Lo que más se busca es dirección, horario y cómo llegar; el 50 % de quien busca en local desde el móvil va a la tienda en un día |
| F15 | Think with Google, «Mobile location searches to store visit data», 26-07-2018 (datos de 2016, EE. UU.). https://www.thinkwithgoogle.com/consumer-insights/consumer-trends/mobile-location-searches-to-store-visit-data | El 76 % de quien busca algo cercano en el móvil visita un negocio en un día |

Skills aplicadas: `site-architecture` (cabecera de 4–7 entradas, pie por grupos), `cro` (una acción principal,
prueba junto a la acción), `seo-audit` (datos de negocio coherentes, ficha de Google), `schema` (`LocalBusiness` y
`WebSite`), `impeccable/reference/layout.md` (la prueba de entrecerrar los ojos: principal, secundario y grupos
en orden) y `clarify.md` (un dato por momento, la acción siguiente clara).
