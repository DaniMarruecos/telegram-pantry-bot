# Recorridos hasta pedir precio — megasl.com

Arquitecto de la web · 28-11-2026.
Va con `estrategia/mapa-web.md` (qué páginas hay y qué búsqueda cubre cada una). Aquí: qué elige el cliente, qué
le pide el formulario, qué recibe MEGA y qué recibe el cliente, producto a producto.
Fuentes: `investigacion/clientes.md` (qué pide hoy MEGA para presupuestar), `investigacion/busquedas.md` §0 y §1–2
(cómo lo piden los demás y cómo se busca), `investigacion/competencia.md` §5 (formatos de despiece),
`investigacion/referencias-diseno.md` §3 punto 6 («un boceto vale», «seis datos bastan»), skill `cro`
(`references/form.md`).

**Leyenda:** `[confirmar]` = lo tiene que dar el negocio; al lado va qué hace el formulario mientras no llegue.
`[I]` = decisión mía. `[V]` = lo dice la fuente.

---

## 1. Reglas comunes a todos los formularios

1. **Pedir lo mínimo y decirlo.** Cada formulario empieza con una línea: qué necesitamos para darte precio y que
   una foto o un boceto a mano vale. El resto de campos tiene un valor por defecto («Aconsejadme», «Aún no lo
   sé») y se puede dejar como está.
2. **Llega sabiendo de dónde vienes.** El formulario vive al final de cada página de producto (ancla
   `#pide-precio`) y en `/presupuesto/`. Se abre con parámetros: `?producto=encimera&material=compacto&uso=lavadora`.
   Lo que traiga el enlace ya viene marcado. El campo `origen` (URL de la página) se rellena solo.
3. **Toques antes que teclado.** Opciones como botones grandes (radio y casillas con su etiqueta, 44 px o más),
   no desplegables. Teclado numérico en las medidas (`inputmode="decimal"`), `autocomplete` en nombre, teléfono,
   email y código postal.
4. **Preguntas como las haría el del mostrador**: «¿Para dónde es?», «¿De qué material?», no «Tipo de producto».
   El texto exacto lo escribe el redactor; el consejo de oficio va al lado del campo (`referencias-diseno.md`,
   van Steen).
5. **Dos formas de enviar, el cliente elige:**
   - **«Enviar por WhatsApp»** (principal en móvil): abre WhatsApp con el mensaje ya escrito para MEGA. Por este
     camino no hace falta pedir teléfono: MEGA ya lo ve en el chat.
   - **«Enviar por la web»**: el pedido llega por email a MEGA. Aquí sí hace falta un teléfono o un email (uno de
     los dos, no los dos).
   Debajo, «Copiar el texto» por si WhatsApp no se abre (ordenador sin WhatsApp).
6. **Adjuntos:** fotos (también HEIC del iPhone), PDF; en corte, además Excel (.xlsx, .xls), CSV y texto. Hasta
   5 archivos y 20 MB en total; las fotos se reducen en el móvil antes de subir [I, lo afina el dev back].
7. **Nada obligatorio que no sirva para dar precio.** Fuera la dirección postal y el captcha visible del formulario
   de hoy [V megasl.com/contacto]. Antispam invisible (Altcha o equivalente) y un campo trampa.
8. **Errores en positivo y en el sitio**: «Pon el largo o añade una foto y te lo calculamos», nunca un rojo
   arriba del todo.
9. **Protección de datos**: una línea bajo el botón (quién trata los datos, para qué y enlace a privacidad). La base
   es atender tu petición de presupuesto; si hace falta casilla o no lo cierra la revisión legal
   (`investigacion/pendiente.md` §7) `[confirmar]`.
10. **Referencia del pedido** en todo: `ENC-2811-7Q4` (producto, día y mes, tres caracteres). Con servidor, la da el
    servidor; en la demo, el navegador. Sirve para que el cliente diga «os escribo por la ENC-2811-7Q4».
11. **Borrador guardado** en el propio navegador mientras rellena, por si salta a WhatsApp y vuelve [I].

Prefijos de referencia: `COR` corte, `ENC` encimera, `CUB` cubrerradiador, `PUE` puertas, `CON` consulta
general, `KIT` frentes e interiores en kit.

### Cómo funciona el envío en cada fase

| | Demo (claude.ai, sin servidor) | Lanzamiento (con `/api/presupuesto`) |
|---|---|---|
| «Enviar por WhatsApp» | Abre `wa.me/<número>?text=…`. Número: el de Daniel, en «Ajustes de la demo» [V `estado.md`] | Primero guarda el pedido en el servidor (email a MEGA con adjuntos); luego abre WhatsApp con el texto y la referencia. Si el servidor falla, abre WhatsApp igual: el pedido nunca se pierde |
| Adjuntos por WhatsApp | El mensaje dice «Te mando la foto ahora por aquí» y la pantalla recuerda adjuntarla en el chat | Van en el email; el mensaje de WhatsApp dice «la foto va con el pedido ENC-…» |
| «Enviar por la web» | Abre el email del cliente (`mailto:`) con el texto; sin adjuntos | Email a MEGA y acuse al cliente si dio email |
| Número de WhatsApp real | — | 660 079 491 `[confirmar número y quién lo atiende]` |

---

## 2. Encimera (`/encimeras/`) [demo]

**Objetivo medible:** pedir precio de una encimera en **menos de 1 minuto en el móvil** (§9).

### Lo que elige el cliente

| Pregunta | Opciones | Por defecto | Obligatorio | Notas |
|---|---|---|---|---|
| ¿Para dónde es? | Cocina · Baño o lavabo · Lavadora y secadora · Escritorio o mesa · Otro | La del enlace (`?uso=`) o ninguna | No | Usos sacados del autocompletado [V `busquedas.md` §0.2]. Si no es cocina, se esconden forma e huecos de placa: el pedido queda en 4 campos |
| ¿De qué material? | Madera maciza · Laminada · Compacto · Aconsejadme | La del enlace (`?material=`) o «Aconsejadme» | Sí (ya viene marcado) | Un material que el negocio no confirme se quita `[confirmar]` |
| ¿Qué madera? (solo maciza) | Roble · Haya · Abeto · Otra | Ninguna | No | Las tres del catálogo de alistonado [V megasl.com]; como encimera `[confirmar]` |
| ¿Qué forma tiene? (solo cocina) | Recta · En L · En U · Con isla | Recta | No | Dibujo pequeño en cada botón. Da el número de tramos |
| Largo de cada tramo (cm) | 1, 2 o 3 campos según la forma (la isla añade uno) | Vacío | **Sí, o una foto** | Consejo al lado: «Mide por el lado de la pared. Si dudas, pon lo que tengas y lo repasamos contigo» |
| Fondo (cm) | Campo | Vacío | No | |
| Grosor | «El que me aconsejéis» · grosores que trabajen | «El que me aconsejéis» | No | Grosores `[confirmar]`; mientras, solo la opción por defecto |
| ¿Lleva huecos? (solo cocina) | Placa · Fregadero · Ninguno · No lo sé | «No lo sé» | No | Si el negocio no hace huecos, la pregunta se queda (el dato le sirve igual) y la página lo explica `[confirmar]` |
| ¿Ya tienes la encimera y solo hay que cortarla? | Sí · No | No | No | Solo si cortan encimeras no compradas aquí `[confirmar]` |
| ¿Cómo la quieres? | La recojo en Mendívil 24 · Que me la llevéis · Instalada · Aún no lo sé | «Aún no lo sé» | No | Opciones que no ofrezcan se quitan `[confirmar]` |
| Foto o boceto | Botón «Añadir foto» (abre cámara o galería) | — | **Sí, o el largo** | «Una foto del hueco o un dibujo a mano con las medidas vale» |
| Tu nombre | Texto | — | Sí | |
| Teléfono o email | Texto | — | Solo si envía por la web | |
| Código postal | Texto | — | Solo si «Que me la llevéis» o «Instalada» | Para saber si está en zona `[confirmar zona]` |
| ¿Algo más? | Texto libre | — | No | |
| Soy profesional | Casilla | No | No | Carpintero, montador, reformista |

**Mínimo para enviar:** nombre + (largo del primer tramo **o** una foto). Todo lo demás ya tiene valor.

### Lo que recibe MEGA

**Por WhatsApp** (texto que se genera; la redacción final, del redactor):
```
Hola, soy Laura. Os pido precio de una encimera (ref. ENC-2811-7Q4).
- Para: cocina
- Material: compacto
- Forma: en L. Tramo 1: 240 cm. Tramo 2: 120 cm. Fondo: 62 cm
- Grosor: el que me aconsejéis
- Huecos: placa y fregadero
- La quiero: la recojo en Mendívil 24
- Foto: os la mando ahora por aquí
Enviado desde megasl.com/encimeras
```
Si es una pieza sencilla (lavadora, escritorio, lavabo): tres líneas (uso, material, medidas) y la foto.

**Por email** (con servidor):
- Asunto: `Encimera | compacto | en L 240 + 120 cm | Laura | ENC-2811-7Q4`
- Cuerpo: las mismas líneas, en el orden en que el taller las usa; los adjuntos; el contacto con dos enlaces que se
  pulsan desde el móvil: «Responder por WhatsApp» (abre el chat con el cliente y el saludo escrito: «Hola Laura, te
  escribimos de Maderas Eugenio García por tu encimera ENC-2811-7Q4») y «Llamar». Página de origen, fecha y hora.
  `Responder a` = email del cliente. Versión en texto plano.

### Lo que recibe el cliente
- **En pantalla:** «Recibido» con el resumen de lo que ha mandado, la referencia, qué pasa ahora (lo mira el
  taller, te contestamos con precio en `[confirmar plazo de respuesta]`; sin dato: «en horario de tienda»), el
  horario y la dirección, y «¿Prisa? Llama al 915 510 262».
- **Por email** (si lo dio y envió por la web): acuse con la copia del pedido y la referencia.
- **Por WhatsApp:** el propio chat es su copia.

---

## 3. Corte y canteado de tablero (`/corte-de-tableros/`) [demo]

Tres entradas según cómo tenga el cliente el despiece. La primera pregunta del formulario es esa:
**«¿Cómo tienes el despiece?»**

| Entrada | Para quién | Qué pide |
|---|---|---|
| **A. En un archivo** | Profesional; quien usa SketchUp, OpenCutList, Excel; o una foto de la hoja a mano | Subir el archivo (obligatorio). Lo demás, «viene en el archivo» por defecto |
| **B. Lo apunto aquí** | Particular con pocas piezas | Tabla de piezas en la web (la herramienta que ya existe en `web-base/src/components/Taller.astro`, simplificada) |
| **C. Tengo una idea, no un despiece** | Particular que no sabe sacar las piezas | Foto o boceto y una frase («estantería de 180 × 80 con 5 baldas»). MEGA ayuda: «Díganos qué necesita y nosotros le daremos forma» [V megasl.com] |

### Campos

| Pregunta | Opciones | Por defecto | Obligatorio | Notas |
|---|---|---|---|---|
| Archivo (A) o foto (C) | .xlsx .xls .csv .txt .pdf .jpg .png .heic | — | Sí en A y C | Plantilla Excel descargable al lado, con las columnas de `competencia.md` §5.2. CSV con coma, punto y coma o tabulador; Excel español (Windows-1252, coma decimal) [V §5.2] |
| Piezas (B) | Filas: uds, largo mm, ancho mm, canto (ninguno · 1 largo · 2 largos · todo · otro), veta (opcional) | Una fila vacía | Sí en B (al menos una) | Botón «Añadir pieza». Más de 25 filas: se ofrece «Descargar en Excel» y mandarlo como archivo |
| Tablero | Melamina · Compacto · MDF · Aglomerado · Contrachapado · Otro · Viene en el archivo | A: «Viene en el archivo»; B y C: ninguno | Sí en B | Lista de `negocio.md` |
| Grosor | 10 · 16 · 19 mm · Otro · Viene en el archivo | Igual que arriba | No | Gruesos de melamina [V]; el resto según tablero |
| Decorado | Carta de decorados (la que ya tiene `negocio.ts`) · Texto libre | Ninguno | No | «Puedes ver las muestras en la exposición» [V] |
| Canto | Sin canto · PVC · ABS · Macizo · Otro · Viene en el archivo | A: «Viene en el archivo» | No | |
| Mecanizado | Bisagras · Canales · Ingletes · Formas o curvas · Otro (texto) | Ninguno | No | Lista de megasl.com/servicios [V] |
| ¿El tablero es vuestro o lo traigo yo? | Vuestro · Lo traigo yo | Vuestro | No | **Solo si el negocio corta tablero ajeno** `[confirmar]`; si no, la pregunta no sale |
| ¿Para cuándo? | Fecha · Sin prisa | Sin prisa | No | Plazo habitual al lado `[confirmar]`; sin dato: «te decimos el plazo con el precio» |
| ¿Cómo lo quieres? | Lo recojo en Mendívil 24 · Que me lo llevéis | Lo recojo | No | Entrega `[confirmar]`; si no hay, solo recogida |
| Soy profesional | Casilla + empresa (opcional) | No | No | |
| Nombre, teléfono o email, código postal (si entrega), ¿algo más? | Como en encimera | | Igual que en encimera | |

**Mínimo para enviar:** nombre + (un archivo **o** una pieza **o** una foto).

**Precio orientativo (opcional, entrada B):** con los precios publicados ya se puede calcular un orientativo:
tableros enteros que salen del despiece (la herramienta ya los cuenta) × precio del tablero + metros de canto ×
1,95 € (IVA incluido) [V megasl.com/ofertas, 28-11-2026]. Va con la fecha de la tarifa y la frase «sin cortes
especiales ni mecanizado». **Se enseña solo si el negocio confirma la vigencia y si el corte entra gratis**
`[confirmar]`; si no, la herramienta cuenta tableros y piezas y el precio llega en el presupuesto.

### Lo que recibe MEGA

**Por WhatsApp (entrada B):**
```
Hola, soy Pablo. Os paso un despiece para cortar (ref. COR-2811-K3D).
Tablero: melamina blanca 16 mm. Canto: PVC.
Piezas (uds x largo x ancho en mm):
- 2 x 720 x 560, canto en 1 largo
- 4 x 560 x 300, sin canto
- 1 x 1200 x 560, canto en 2 largos y 1 ancho
Mecanizado: bisagras en las 2 puertas
Lo recojo en Mendívil 24. Sin prisa.
Soy profesional.
Enviado desde megasl.com/corte-de-tableros
```
Entrada A: «Os mando el despiece en archivo» + tablero, canto y fecha si los puso. Entrada C: la frase del cliente
+ «os mando el boceto».

**Por email (con servidor):** asunto `Corte | melamina blanca 16 | 7 piezas | Pablo | COR-2811-K3D`; las piezas
también como CSV adjunto con las columnas de la plantilla, para meterlas en el optimizador del taller sin
volver a teclear [I]; el archivo original del cliente; contacto con «Responder por WhatsApp» y «Llamar».

### Lo que recibe el cliente
Como en encimera, más la lista de piezas que ha mandado y, en la entrada B, el botón «Descargar mi despiece»
(CSV) para guardarlo.

---

## 4. Cubrerradiador (`/cubrerradiadores/`) [demo opcional]

| Pregunta | Opciones | Por defecto | Obligatorio | Notas |
|---|---|---|---|---|
| Modelo | 10 botones con foto (Serena, Veritas, Veritas con cajón, Caelum, Glass, Gades, Híspalis, Toletum, Olas, Mallorca) · Aconsejadme | El del enlace o «Aconsejadme» | Sí (ya viene marcado) | [V megasl.com] |
| Medidas del radiador: ancho, alto, fondo (cm) | 3 campos | Vacíos | **Sí, o una foto** | Al lado, la medida del mueble calculada con la regla del modelo (Serena +5 ancho, +3 alto, +5 fondo; Veritas +8 ancho; Veritas con cajón +15 alto; Caelum +6 ancho y +5 alto; Glass +8, +4, +6) [V]. Modelos sin regla publicada: solo se piden las medidas del radiador `[confirmar reglas]`. Calculadora ya hecha en `web-base/` |
| Acabado | Madera (18 colores) · Lacado blanco · Lacado blanco roto · Aconsejadme | «Aconsejadme» | No | [V] |
| ¿Hay rodapié debajo? | Sí · No | No lo sé | No | Corte de rodapié sin coste [V] |
| ¿Instalado o para recoger? | Instalado · Lo recojo | Instalado | No | |
| Código postal | Texto | — | Solo si instalado | Instalación en Madrid capital [V megasl.com] o Comunidad [V armariosmadrid.online] `[confirmar]`. Fuera de zona: «Te lo dejamos listo para recoger» `[confirmar]` |
| Foto del radiador | Botón | — | Sí, o las medidas | Es lo que ya piden en armariosmadrid.online [V] |
| Nombre, contacto | Como en encimera | | | |

**Precio en pantalla:** «desde» por tipo (lacados desde 202 €, madera desde 164 €, instalación desde 85 €)
[V armariosmadrid.online] `[confirmar vigencia e IVA]`. Plazo: unos 30 días e instalación en el día [V].

**WhatsApp:**
```
Hola, soy Marta. Os pido precio de un cubrerradiador (ref. CUB-2811-P8M).
- Modelo: Serena, lacado blanco
- Radiador: 80 x 65 x 10 cm (mueble: 85 x 68 x 15 cm)
- Hay rodapié
- Instalado en 28018
- Foto: os la mando ahora por aquí
Enviado desde megasl.com/cubrerradiadores
```

---

## 5. Puertas lacadas (`/puertas-lacadas/`) [F2]

| Pregunta | Opciones | Por defecto | Obligatorio | Notas |
|---|---|---|---|---|
| Modelo | Los 23 de la tarifa, con foto y precio en block / instalada | El del enlace | Sí | [V megasl.com/ofertas/puertas-lacadas-en-blanco, 28-11-2026] `[confirmar vigencia]` |
| ¿Cuántas puertas? | Número | 5 | Sí | Tarifa desde 5 puertas [V]. Con menos: «Te damos precio igual» `[confirmar qué hacen con 1–4]` |
| ¿En block o instaladas? | En block · Instaladas | Instaladas | Sí | |
| ¿Quitamos las viejas? | Sí · No | Sí | No | Retirada de las antiguas [V] |
| Código postal | Texto | — | Si instaladas | Madrid capital [V] |
| ¿Alguna medida especial o corredera? | Texto + foto | — | No | |
| Nombre, contacto | | | | |

**Total orientativo en pantalla:** precio del modelo × número de puertas, sin IVA y con IVA, con la fecha de la
tarifa. Condiciones al lado (transporte incluido, herrajes y manivela incluidos, cristales aparte, instalación en
2 días en la mayoría de casos) [V].

---

## 6. Armario a medida instalado → armariosmadrid.online

No hay formulario en megasl.com. La tarjeta «Armarios» (portada, menú y `/presupuesto/`) lleva a
`https://www.armariosmadrid.online/presupuesto-armarios-a-medida-madrid/` con
`?utm_source=megasl.com&utm_medium=referral` para saber cuántos llegan desde aquí. Allí ya piden medidas, frente,
número de puertas, interiores, ascensor y retirada del armario viejo [V `clientes.md` §1.2].
`[confirmar el reparto: mapa-web.md §1]`

**Frentes e interiores en kit para montar tú** (`/armarios-en-kit/`, F3, `KIT`): hueco (ancho, alto, fondo),
número de puertas, abatible o corredera, referencia de frente, módulos interiores (A–G de megasl.com [V]), foto
del hueco; recoger en Mendívil 24. `[confirmar si lo venden a particulares y con qué precio]`.

---

## 7. Consulta general y «Nosotros te llamamos» (`/contacto/` y `/presupuesto/` → «Otra cosa») [demo]

| Pregunta | Obligatorio |
|---|---|
| ¿Qué necesitas? (texto libre) | Sí, o una foto |
| Foto (opcional) | — |
| Nombre | Sí |
| Teléfono | Si elige «Llamadme» o envía por la web |
| ¿Prefieres que te llamemos? Mañana · Tarde | No |

Sustituye a la página «Nosotros te llamamos» de hoy, que pedía nombre, teléfono, mañana o tarde y productos
[V `clientes.md` §1.1]. Referencia `CON-…`.

---

## 8. Lo que el dev back recibe en cada pedido

Un solo esquema para todos los productos; lo propio de cada uno va en `datos`.

```json
{
  "ref": "ENC-2811-7Q4",
  "producto": "encimera",
  "origen": "https://www.megasl.com/encimeras/",
  "canal": "whatsapp | web",
  "fecha": "2026-11-28T12:40:00+01:00",
  "contacto": {
    "nombre": "Laura",
    "telefono": "opcional",
    "email": "opcional",
    "prefiere": "whatsapp | llamada | email",
    "franja": "mañana | tarde | null",
    "codigo_postal": "opcional",
    "profesional": false,
    "empresa": "opcional"
  },
  "datos": {
    "uso": "cocina",
    "material": "compacto",
    "especie": null,
    "forma": "L",
    "tramos_cm": [240, 120],
    "fondo_cm": 62,
    "grosor": "aconsejadme",
    "huecos": ["placa", "fregadero"],
    "solo_corte": false,
    "entrega": "recoger"
  },
  "comentario": "opcional",
  "adjuntos": [{ "nombre": "cocina.jpg", "tipo": "image/jpeg", "bytes": 1840000 }]
}
```

`datos` por producto: **corte** `{ entrada: "archivo|piezas|idea", tablero, grosor, decorado, canto, mecanizado[],
tablero_propio, para_cuando, entrega, piezas: [{ uds, largo_mm, ancho_mm, canto, veta }], idea }`;
**cubrerradiador** `{ modelo, radiador_cm: {ancho, alto, fondo}, mueble_cm, acabado, rodapie, instalado }`;
**puertas** `{ modelo, unidades, modo: "block|instalada", retirar, especial }`; **general** `{ texto }`.

Validación en servidor con el mismo mínimo de cada producto. El texto de WhatsApp y el del email salen de una
única función que recibe este objeto, para que los dos digan lo mismo [I].

---

## 9. Objetivo medible: encimera en menos de 1 minuto en el móvil

**Recorrido que se cronometra** (cocina recta, con foto, envío por WhatsApp), a 390 px:

| Paso | Acción | Tiempo estimado [I] |
|---|---|---|
| 1 | Llega a `/encimeras/` y pulsa «Pide precio» (baja al formulario) | 3 s |
| 2 | Toca «Cocina» y el material (o deja «Aconsejadme») | 4 s |
| 3 | Escribe el largo («240») | 5 s |
| 4 | «Añadir foto» → hace la foto → aceptar | 15 s |
| 5 | Escribe su nombre | 5 s |
| 6 | «Enviar por WhatsApp» → WhatsApp se abre con el texto → enviar | 6 s |
| | **Total** | **unos 40 s**: 2 campos de texto, unos 7 toques |

**Cómo se comprueba:**
1. **Antes de la reunión:** 5 personas que no hayan visto la web (no de la oficina), con su propio móvil, desde el
   enlace de la demo; se cronometra desde que la página carga hasta que WhatsApp se abre. Pasa si la mediana es
   menor de 60 s y ninguna se queda atascada. Lo hace control de calidad.
2. **Prueba automática:** un test de Playwright a 390 px que rellena el mínimo (nombre + largo) y comprueba que el
   enlace de WhatsApp lleva todos los datos, y que no hay más de 2 campos de texto obligatorios.
3. **Con la web publicada:** el tiempo entre el primer toque en el formulario y el envío (eventos de §10); la mediana
   semanal tiene que quedar por debajo de 60 s.

---

## 10. Qué se mide (analítica sin cookies)

Eventos, todos con `producto` y `origen`:
`formulario_empezado` (primer toque), `adjunto_añadido`, `enviado_whatsapp`, `enviado_web`, `envio_fallido`,
`llamar` (pulsa el teléfono), `whatsapp_directo` (botón de cabecera), `como_llegar` (abre el mapa),
`salida_armarios` (va a armariosmadrid.online).

Con eso salen: pedidos por producto y canal, % de formularios empezados que se envían, tiempo hasta enviar y qué
páginas traen pedidos. La herramienta (Plausible, Umami o similar, sin cookies para no necesitar aviso) la elige el
dev back. La cifra objetivo de conversión se pone tras 4 semanas de datos, no antes.

---

## 11. Lo que queda `[confirmar]` y qué hace el formulario mientras

| Dato | Sin él |
|---|---|
| Materiales de encimera, grosores, huecos, entrega o instalación | Se ofrecen las opciones genéricas y «Aconsejadme»; MEGA lo aclara al responder |
| Cortan encimera o tablero que no compraste aquí | La pregunta no sale |
| Nº de piezas del corte gratis y vigencia de precios | No se enseña el precio orientativo del corte |
| Plazo de corte y de respuesta | «Te decimos el plazo con el precio» / «te contestamos en horario de tienda» |
| Zona de instalación | Se pide el código postal y MEGA responde si llega |
| Número de WhatsApp y quién lo atiende | En la demo, el de Daniel; en producción no se publica hasta confirmarlo (solo «Enviar por la web» y teléfono) |
| Reglas de medida de 5 modelos de cubrerradiador | Se piden las medidas del radiador sin calcular el mueble |
| Qué hacen con 1–4 puertas lacadas | «Te damos precio igual» sin total orientativo |
| Texto legal del formulario | Línea informativa provisional; la cierra la revisión legal |
