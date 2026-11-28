# Pide precio `/presupuesto/`

Redactor · 28-11-2026. Página: `estrategia/mapa-web.md` §4.6. Formulario general: `estrategia/recorridos.md` §7.
Comunes: `comun.md` §4. Convención: la frase funciona sin el dato; `[confirmar: …]` lleva la versión con el dato.

> No es una página de contenido: es la puerta común a los formularios. Se abre desde el botón «Pide precio» fuera de
> las páginas de producto. Con `?producto=encimera` (o corte, cubrerradiador, puertas, otra) se abre directo en ese
> formulario y este texto de arriba no se ve.

## Meta

- **title** (36): `Pide precio | Maderas Eugenio García`
- **description** (113): `Elige qué necesitas y mándanos las medidas o una foto. Te contestamos con el precio. Calle Mendívil 24, Vallecas.`
- **robots:** `noindex` (fuera del sitemap).

---

## 1. Entrada

**H1:** `¿Qué necesitas?`

**Entradilla:**
No hace falta que lo tengas todo decidido. Con unas medidas, una foto del hueco o un dibujo a mano podemos empezar,
y lo que falte te lo preguntamos nosotros.

---

## 2. Elige (una tarjeta por producto)

| Tarjeta | Línea de apoyo | Abre |
|---|---|---|
| **Cortar tablero** | `Me pasáis el despiece cortado y canteado.` | Formulario de corte |
| **Una encimera** | `De madera, laminada o de compacto.` | Formulario de encimera |
| **Un cubrerradiador** | `A la medida de mi radiador.` | Formulario de cubrerradiador |
| **Puertas lacadas** | `Para cambiar las puertas de casa.` | Formulario de puertas (F2). En la demo: enlace a la página actual de ofertas |
| **Un armario** ↗ | `Empotrado o vestidor, medido e instalado. Se pide en nuestra web de armarios.` | armariosmadrid.online/presupuesto-armarios-a-medida-madrid/ |
| **Otra cosa** | `Cuéntanoslo con tus palabras.` | Formulario general (abajo) |

Texto accesible del grupo: `¿Qué necesitas? Elige una opción.`

Al volver a esta pantalla desde un formulario: `Cambiar de producto` (lo escrito se guarda).

---

## 3. Formulario general («Otra cosa»), referencia `CON`

**H2:** `Cuéntanos qué tienes entre manos`

**Entradilla:** `Cuéntanoslo como se lo contarías a alguien en el mostrador. Si tienes una foto o un dibujo, añádelo.`

| Etiqueta | Ejemplo / opciones | Ayuda | Obligatorio |
|---|---|---|---|
| **¿Qué necesitas?** | `Quiero unas baldas de roble para el hueco del salón, de 90 cm cada una.` | — | Sí, o una foto |
| **Foto o dibujo** | Botón `Añadir foto` | `Opcional.` | — |
| **Tu nombre** | `Laura` | — | Sí |
| **Teléfono** | `600 000 000` | `Para llamarte si lo prefieres, o si lo mandas por la web.` | Si elige que le llamemos o envía por la web |
| **Email** (opcional) | `tu@email.com` | — | No |
| **¿Cómo prefieres que te contestemos?** | WhatsApp · Que me llaméis · Email | — | No |
| **¿Mejor por la mañana o por la tarde?** | Mañana · Tarde · Me da igual | — | Si elige «Que me llaméis» |

**Errores propios:**

| Cuándo | Texto |
|---|---|
| Ni texto ni foto | `Cuéntanos en una frase qué necesitas, o añade una foto.` |
| Elige que le llamemos sin teléfono | `Déjanos el teléfono para poder llamarte.` |

**«Recibido»:** base de `comun.md` §4.7 con el resumen `«{texto}»`. Si pidió llamada:
`Te llamamos {por la mañana | por la tarde} desde el 915 510 262.` [confirmar: número desde el que llamáis]

### WhatsApp que se genera

```
Hola, soy {nombre}. Os escribo desde la web (ref. {ref}).
{texto}
{Foto: os la mando ahora por aquí}
{Si preferís llamarme: {telefono}, mejor por la {mañana | tarde}.}
Enviado desde megasl.com/presupuesto
```

Ejemplo:
```
Hola, soy Andrés. Os escribo desde la web (ref. CON-2811-4TB).
Quiero unas baldas de roble para el hueco del salón, de 90 cm cada una.
Foto: os la mando ahora por aquí
Enviado desde megasl.com/presupuesto
```

### Email a MEGA (con servidor)

- **Asunto:** `Consulta | {primeras 6 palabras del texto} | {nombre} | {ref}`
  Ejemplo: `Consulta | Quiero unas baldas de roble para | Andrés | CON-2811-4TB`
- **Cuerpo:** el texto, la foto, la preferencia de contacto y lo común de `comun.md` §4.9.
- **Saludo de «Responder por WhatsApp»:** `Hola Andrés, te escribimos de Maderas Eugenio García por tu consulta CON-2811-4TB.`

---

## 4. Puertas lacadas (para F2; en la demo no hay formulario)

Para que el dev front no tenga que inventar nada cuando llegue:

- **H2:** `Pide precio de tus puertas`
- **Etiquetas:** `¿Qué modelo?` · `¿Cuántas puertas?` (ayuda: `La tarifa es a partir de 5 puertas.` [confirmar: qué hacéis con 1 a 4; sin dato: «Si son menos, te damos precio igual»]) · `¿En block o instaladas?` (ayuda: `En block es la puerta montada en su marco, lista para colocar.`) · `¿Quitamos las viejas?` · `Código postal` · `¿Alguna medida especial o corredera?`
- **Total en pantalla:** `{n} puertas {modelo} {en block | instaladas}: {total} € sin IVA, {total_iva} € con IVA. Tarifa del {fecha}.` [confirmar: vigencia]
- **WhatsApp:**
```
Hola, soy {nombre}. Os pido precio de puertas lacadas (ref. {ref}).
- Modelo: {modelo}
- {n} puertas, {en block | instaladas}
- {Quitáis las viejas | Las viejas las quito yo}
- {Código postal: {cp}}
{Algo más: {comentario}}
Enviado desde megasl.com/puertas-lacadas
```
- **Asunto del email:** `Puertas | {modelo} x {n} | {block | instaladas} | {nombre} | {ref}`
