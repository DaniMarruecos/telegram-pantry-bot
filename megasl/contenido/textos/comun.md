# Textos comunes: cabecera, menú, pie y formularios

Redactor · 28-11-2026. Voz: `contenido/voz.md`. Estructura: `estrategia/mapa-web.md` §5 y `estrategia/recorridos.md` §1.
Convención: `[confirmar: …]` lleva al lado la versión con el dato que falta; la frase de antes funciona sin él.
Las variables van entre llaves: `{nombre}`, `{ref}`.

---

## 1. Cabecera

**Logo (texto alternativo):** `Maderas Eugenio García (MEGA), inicio`

**Línea bajo el logo** (escritorio, si el diseño la quiere): `Almacén de tablero y taller · Puente de Vallecas`

### Menú de escritorio (de izquierda a derecha)

| Texto | Enlace | Nota |
|---|---|---|
| Corte de tablero | `/corte-de-tableros/` | |
| Encimeras | `/encimeras/` | |
| Puertas lacadas | `/puertas-lacadas/` | En la demo, a la página actual de ofertas de megasl.com |
| Cubrerradiadores | `/cubrerradiadores/` | |
| Armarios | armariosmadrid.online | Icono pequeño de «sale de la web». Texto para lectores de pantalla: `Armarios (en nuestra web de armarios, se abre aparte)` |
| Contacto | `/contacto/` | |
| **Pide precio** (botón) | `#pide-precio` en páginas de producto; `/presupuesto/` en el resto | |

### Móvil (390 px)

- Botones de la cabecera: `WhatsApp` · `Menú` (al abrir: `Cerrar`).
- Al final del menú abierto:
  - `915 510 262`
  - `Calle Mendívil 24, Puente de Vallecas`
  - `Llámanos antes de venir` [confirmar: horario único, p. ej. «De lunes a jueves, de 9 a 13 y de 16 a 19. Viernes, de 9 a 13»]
- **Barra fija abajo** (páginas de producto): `Pide precio` · `Llamar`.

Texto accesible del botón de WhatsApp: `Escríbenos por WhatsApp (se abre la aplicación)`.

---

## 2. Pie

**Lo que hacemos**
- Corte y canteado de tablero
- Encimeras a medida
- Puertas lacadas
- Cubrerradiadores
- Catálogo de tableros (F2)
- Compacto HPL (F2)
- Armarios a medida (en armariosmadrid.online)

**El almacén**
- Quiénes somos (F2)
- Trabajos hechos (F2)
- Cómo llegar y horario
- Consejos (F2)

**Habla con nosotros**
- Calle Mendívil 24, 28038 Madrid
- 915 510 262
- WhatsApp [confirmar: 660 079 491 y quién lo atiende]
- megasl@megasl.com
- Llámanos antes de venir [confirmar: horario único]
- Pide precio

**Legal**
- Aviso legal
- Privacidad
- Cookies (solo si hay alguna)

**Última línea:** `Maderas Eugenio García SL · CIF B79302261 · Calle Mendívil 24, 28038 Madrid`

> Sin frase de cierre ni eslogan: el pie lleva datos. «Desde 1989» va en el texto de cada página, no aquí, para no
> repetirlo en todas.

---

## 3. Migas de pan

`Inicio › Corte de tablero` · `Inicio › Encimeras` · `Inicio › Cubrerradiadores` · `Inicio › Pide precio` ·
`Inicio › Contacto`. Texto accesible del bloque: `Estás en`.

---

## 4. Formularios: lo que comparten todos

Cada formulario de producto tiene sus campos en su página. Esto es lo común.

### 4.1 Campos de contacto (al final de cada formulario)

| Etiqueta | Ayuda bajo el campo | Ejemplo dentro del campo |
|---|---|---|
| **Tu nombre** | — | `Laura` |
| **Teléfono o email** | `Solo si lo mandas por la web. Por WhatsApp ya vemos tu número.` | `600 000 000 o tu@email.com` |
| **Código postal** (solo si pide entrega o instalación) | `Para saber si llegamos hasta tu casa.` | `28038` |
| **¿Algo más?** | — | `Lo que quieras contarnos: para cuándo lo necesitas, dudas, cómo es el sitio.` |
| **Soy profesional** (casilla) | `Carpintero, montador, reformista…` | — |
| **Empresa** (si marca profesional; opcional) | — | — |

### 4.2 Adjuntos

- Botón: `Añadir foto o archivo` (en encimera y cubrerradiador: `Añadir foto`).
- Ayuda: `Hasta 5 archivos. Desde el móvil se abre la cámara.`
- Mientras sube: `Subiendo {archivo}…`
- Subido: `{archivo} · {tamaño}` y el botón `Quitar`.
- Recordatorio si envía por WhatsApp con foto (demo): `Cuando se abra WhatsApp, adjunta la foto en el chat: el enlace solo lleva el texto.`

### 4.3 Botones de envío

- Principal: `Enviar por WhatsApp`
- Secundario: `Enviar por la web`
- Debajo, en pequeño: `Copiar el texto` → al pulsar: `Copiado. Pégalo en un mensaje o en un email.`
- Si WhatsApp no se abre (ordenador sin la aplicación): `¿No se ha abierto WhatsApp? Copia el texto y mándalo al 660 079 491, o envíalo por la web.` [confirmar: número de WhatsApp; sin él, solo «envíalo por la web o llámanos al 915 510 262»]

### 4.4 Protección de datos (una línea bajo los botones)

`Usamos estos datos solo para contestarte a este presupuesto. Los trata Maderas Eugenio García SL. Más en Privacidad.`
[confirmar: texto legal definitivo y si hace falta casilla; lo cierra la revisión legal, `investigacion/pendiente.md` §7]

### 4.5 Borrador guardado

`Lo que llevas escrito se queda guardado en este navegador, por si sales a WhatsApp y vuelves.` · Enlace: `Borrar y empezar de nuevo`.

### 4.6 Errores comunes

Se enseñan junto al campo, cuando la persona sale de él o al pulsar enviar. Nunca un aviso rojo arriba del todo.

| Cuándo | Texto |
|---|---|
| Falta el nombre | `¿Cómo te llamas? Es para saber por quién preguntar cuando te contestemos.` |
| Envía por la web sin teléfono ni email | `Déjanos un teléfono o un email para mandarte el precio.` |
| Email mal escrito | `A este email le falta algo. Revisa la @ y lo que va detrás.` |
| Teléfono con menos de 9 cifras | `A este teléfono le faltan cifras. Revísalo.` |
| Código postal que no es de 5 cifras | `El código postal tiene 5 cifras, como 28038.` |
| Archivo de un tipo que no abrimos | `Este archivo no lo podemos abrir. Mándalo como foto, PDF o Excel.` |
| Más de 5 archivos | `Caben 5 archivos. Si tienes más, mándanos el resto por WhatsApp.` |
| Más de 20 MB entre todos | `Entre todos pasan de 20 MB. Quita alguno o mándalo por WhatsApp.` |
| Falla la subida de un archivo | `Esta foto no ha subido. Prueba otra vez o mándala luego por WhatsApp.` |
| Falla el envío por la web | `No ha salido, y no es culpa tuya. Lo que has escrito sigue aquí: prueba otra vez, mándalo por WhatsApp o llámanos al 915 510 262.` |
| Sin conexión | `Parece que no hay conexión. Tu pedido sigue escrito aquí; envíalo cuando vuelva.` |

### 4.7 Pantalla de «Recibido» (base común; cada página añade su resumen)

> **Recibido, {nombre}.**
> Tu pedido es el **{ref}**. Si nos llamas o nos escribes, dinos ese número y lo encontramos enseguida.
>
> **Qué pasa ahora:** lo mira el taller y te contestamos con el precio en horario de tienda.
> [confirmar: plazo de respuesta, p. ej. «te contestamos con el precio en un día laborable»]
>
> **Lo que nos has mandado:** {resumen}
>
> ¿Prisa? Llama al 915 510 262.
> Estamos en Calle Mendívil 24, Puente de Vallecas. [confirmar: horario]
>
> Botones: `Descargar mi pedido` (solo corte) · `Volver a la página`

Versión si envió por WhatsApp (la pantalla se queda detrás de WhatsApp):
> **Se ha abierto WhatsApp con tu pedido {ref}.** Pulsa enviar en el chat para que nos llegue. Si añadiste fotos,
> adjúntalas ahí mismo.

### 4.8 Email de acuse al cliente (solo si envió por la web y dio email; F2, con servidor)

- **De:** Maderas Eugenio García `<megasl@megasl.com>` [confirmar: dirección de envío]
- **Asunto:** `Tenemos tu pedido {ref}`
- **Cuerpo:**

```
Hola, {nombre}:

Nos ha llegado tu pedido {ref} desde megasl.com. Lo mira el taller y te contestamos con el precio
[en horario de tienda | confirmar: plazo de respuesta].

Esto es lo que nos has mandado:
{lineas_del_pedido}

Si quieres cambiar algo o añadir una foto, contesta a este email o escríbenos por WhatsApp
[confirmar: 660 079 491] diciendo tu número de pedido.

Maderas Eugenio García
Calle Mendívil 24, 28038 Madrid (Puente de Vallecas)
915 510 262
```

### 4.9 Lo que ve MEGA en cada email de pedido (común a todos los productos)

- **Asunto:** `{Producto} | {dato clave} | {nombre} | {ref}` (cada página da su ejemplo).
- Arriba del todo, dos botones que se pulsan desde el móvil:
  - `Responder por WhatsApp` → abre el chat con el cliente y este saludo ya escrito:
    `Hola {nombre}, te escribimos de Maderas Eugenio García por tu {producto} {ref}.`
  - `Llamar a {nombre}` → `tel:`
- Después, las líneas del pedido (las mismas del WhatsApp), los adjuntos, y al final:
  `Enviado desde {pagina} el {fecha} a las {hora}. Prefiere: {whatsapp | llamada | email}{, por la mañana | por la tarde}.`
- `Responder a` = email del cliente. Siempre con versión en texto plano.

---

## 5. Avisos generales

- **Enlace externo a armarios** (al pasar el ratón o como texto de apoyo): `Los armarios empotrados y vestidores los llevamos en nuestra otra web, armariosmadrid.online.`
- **Dato por confirmar** (marca de la demo, `DemoBar.astro`): `Dato por confirmar`
