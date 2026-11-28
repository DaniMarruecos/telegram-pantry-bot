# Base técnica de la web (Astro)

Proyecto Astro 7 montado sobre **Accessible Astro Starter** (incluud/accessible-astro-starter, MIT):
menú accesible con teclado y versión móvil, enlace para saltar al contenido y SEO.

## Front (28-11-2026)

Estructura sin diseño final: el aspecto visual está entero en **`src/styles/sitio.css`** (variables en `:root`); para
cambiar el diseño se sustituye ese fichero. Páginas: `/`, `/encimeras/`, `/corte-de-tableros/`, `/cubrerradiadores/`,
`/presupuesto/` y `/pendiente/` (las dos últimas, `noindex`), `/contacto/`, 404.

| Pieza | Dónde |
|---|---|
| Datos del negocio | `src/data/negocio.ts` (precios y reglas de medida: colecciones del back, `src/data/precios.ts`) |
| Preguntas para el negocio | `src/data/pendiente.ts` (copiadas de `negocio.md`) → `/pendiente/` |
| Dato por confirmar | `<Confirmar nota="…">` · oculto por defecto; se ve con «Ver lo pendiente de confirmar» (barra de la demo) |
| Fotos | `<Foto src alt nota="Aquí iría una foto vuestra de…">` (astro:assets; la nota solo en modo demo) y `<Hueco>` |
| Formularios | `src/components/formulario/` + `src/scripts/formularios.ts`: validan y escriben con `src/lib/pedido`; con servidor, `POST /api/presupuesto` (reto ALTCHA resuelto en el navegador); sin servidor, WhatsApp o email con el texto listo |
| Demo | `DemoBar.astro` (interruptor, enlace a /pendiente/) y `DemoExtras.astro` (WhatsApp de la demo en localStorage) |
| Corte | cuenta de tableros con `public/js/guillotine-packer.js`; plantilla `public/plantilla-despiece.xlsx` |

Demo en un solo fichero: `python3 scripts/inline.py dist/client salida.html` (todas las páginas, enrutado por `#/ruta/`).

## Medición (Lighthouse móvil, 28-11-2026)
98 velocidad · 100 accesibilidad · 100 buenas prácticas · 100 SEO · LCP 1,8 s · 317 KB.

## Uso
```bash
cd megasl/web-base
npm install --ignore-scripts
npm run build        # genera dist/client (web estática) y dist/server (rutas de API)
```
Para el enlace privado de claude.ai, `scripts/inline.py` mete
estilos, código y fotos en un solo HTML: `python3 scripts/inline.py dist/client salida.html`.
(Desde que hay rutas de API, la parte estática sale en `dist/client/`, no en `dist/`.)

## Back (pedidos, antispam, panel de contenidos)

La web sigue siendo **estática** (`output: 'static'`). Solo las rutas de `src/pages/api/` llevan
`prerender = false` y las sirve el **adaptador de Node** (`@astrojs/node`, modo `standalone`). Dónde alojarlo:
`../estrategia/alojamiento.md` (recomendado: Render en Frankfurt, unos 6,5 €/mes).

### Qué hay

| Ruta / carpeta | Qué hace |
|---|---|
| `POST /api/presupuesto` | Recibe el pedido (multipart con adjuntos, o JSON), lo valida, comprueba el antispam, manda el email a MEGA y el acuse al cliente. |
| `GET /api/altcha` | Reto ALTCHA para el widget del formulario. |
| `GET /api/cms/auth`, `/api/cms/callback` | Entrar en el panel `/admin/` con GitHub. |
| `src/lib/pedido/` | **Compartido con el front** (funciona en el navegador): esquema (`validarPedido`), referencia (`crearReferencia`), textos de WhatsApp y email (`textoWhatsApp`, `enlaceWhatsApp`, `emailNegocio`, `csvPiezas`…). Entrada única: `src/lib/pedido/index.ts`. |
| `src/lib/servidor/` | Solo servidor: antispam, adjuntos, transporte de email, configuración, lógica del endpoint. |
| `src/content/` + `src/content.config.ts` | Colecciones: `negocio` (horario, teléfono, WhatsApp), `textos`, `productos` (precios), `materiales` (tarifas, decorados), `cubrerradiadores` (reglas de medida). |
| `src/lib/contenido.ts` | `horarioTexto()`, `jsonLdNegocio()` (datos estructurados de `mapa-web.md` §8: sin horario ni coordenadas hasta confirmarlos), `negocioParaMensajes()`. |
| `public/admin/` | Panel de contenidos (Sveltia CMS 0.265.2, fijado). |

### Arrancar

```bash
cd megasl/web-base
npm install --ignore-scripts
cp .env.example .env     # y rellena los valores en tu terminal; .env no se sube
npm run dev              # web + API en http://localhost:4321 (EMAIL_TRANSPORTE=consola: no envía nada)
npm test                 # 80 tests (vitest), sin red ni emails reales
npm run build            # dist/client + dist/server
node --env-file=.env dist/server/entry.mjs   # servidor de producción (HOST y PORT opcionales)
```

### Variables de entorno (solo nombres; los valores van en el panel del alojamiento o en `.env`)

| Variable | Obligatoria | Para qué |
|---|---|---|
| `EMAIL_TRANSPORTE` | Sí | `smtp`, `resend` o `consola` (desarrollo). Sin ella, el endpoint responde 503 y el front pasa a WhatsApp. |
| `EMAIL_DESTINO` | Sí | Buzón del taller que recibe los pedidos. |
| `EMAIL_REMITENTE` | Sí | Remitente. Con SMTP de IONOS tiene que ser de @megasl.com. |
| `EMAIL_ACUSE` | No (`si`) | `no` para no mandar copia al cliente. |
| `SMTP_HOST`, `SMTP_PUERTO`, `SMTP_SEGURIDAD`, `SMTP_USUARIO`, `SMTP_CLAVE` | Con `smtp` | Servidor de salida. `SMTP_SEGURIDAD`: `tls` (465), `starttls` (587, por defecto), `ninguna` (solo pruebas locales). |
| `RESEND_API_KEY` | Con `resend` | Clave de Resend. |
| `ALTCHA_HMAC_KEY` | Sí | Clave para firmar los retos (32 caracteres o más; `openssl rand -base64 32`). |
| `ALTCHA_COSTE` | No (2000) | Dificultad del reto (unos 0,5–1,5 s en el navegador). |
| `LIMITE_ENVIOS_HORA`, `LIMITE_ENVIOS_DIA` | No (5 y 20) | Pedidos por IP. |
| `PROXY_SALTOS` | No (0) | `1` detrás del proxy del alojamiento, para leer la IP real. |
| `ADJUNTOS_DIR` | No | Carpeta para copia de los adjuntos (solo con disco persistente). |
| `GITHUB_OAUTH_CLIENT_ID`, `GITHUB_OAUTH_CLIENT_SECRET` | Para el panel | App OAuth de GitHub con vuelta en `https://www.megasl.com/api/cms/callback`. |

Están declaradas por nombre en `astro.config.mjs` (`env.schema`) y se leen en tiempo de ejecución con `getSecret`.
Ningún valor está en el código ni en el repositorio.

### Contrato para el front

**Petición** `POST /api/presupuesto`, `multipart/form-data`:
- `pedido`: JSON con la forma de `../estrategia/recorridos.md` §8, **sin** `ref`, `fecha` ni `adjuntos` (los pone el
  servidor). Valores de las opciones: `src/lib/pedido/opciones.ts`. Las medidas aceptan `"62,5"`.
- `adjuntos`: 0–5 archivos, 20 MB en total, 15 MB cada uno. Fotos (jpg, png, webp, heic), PDF; en corte también xlsx,
  xls, csv y txt. Para el `accept` del input: `aceptados(producto)` de `src/lib/servidor/adjuntos.ts` (mismas reglas).
- `altcha`: lo que deja el widget ALTCHA (`<altcha-widget challenge="/api/altcha" name="altcha">`, widget `altcha` 3.x autoalojado; para que no se vea: `auto="onfocus" display="invisible"`).
- `web_empresa`: campo trampa, oculto a las personas y vacío.

**Respuestas** (JSON, sin caché):

| Estado | Cuerpo | Qué hace el front |
|---|---|---|
| 201 | `{ ok, ref, fecha, producto, resumen[], whatsapp: { texto, enlace }, acuse }` | Pantalla «Recibido» con `ref` y `resumen`. Si el cliente eligió WhatsApp, abrir WhatsApp con `whatsapp.texto` (el `enlace` es `null` hasta confirmar el número de MEGA; el front usa el suyo). |
| 422 | `{ error: 'validacion', mensaje, campos: { 'contacto.nombre': '…', 'datos.tramos_cm.0': '…', adjuntos: '…' } }` | Poner cada mensaje junto a su campo (las claves son la ruta del campo). |
| 400 | `{ error: 'antispam' \| 'formato', mensaje }` | Pedir un reto nuevo y reintentar. |
| 429 | `{ error: 'limite', mensaje }` + `Retry-After` | Enseñar `mensaje` y ofrecer WhatsApp o teléfono. |
| 502 | `{ error: 'envio', mensaje, ref, whatsapp }` | Pasar a WhatsApp con `whatsapp.texto`: el pedido nunca se pierde. |
| 503 | `{ error: 'no_disponible', mensaje }` | Envío por web apagado: plan B de WhatsApp. |

El mismo esquema y los mismos textos sirven sin servidor (demo):
```ts
import { validarPedido, crearReferencia, textoWhatsApp, enlaceWhatsApp } from '../lib/pedido'
const r = validarPedido(datos, { adjuntos: fotos.length })   // r.campos = errores por campo
if (r.ok) {
  const p = { ...r.pedido, ref: crearReferencia(r.pedido.producto), adjuntos: fotos }
  location.href = enlaceWhatsApp(numeroDemo, textoWhatsApp(p))  // «Foto: os la mando ahora por aquí»
}
```
Las frases fijas de los mensajes están juntas en `TEXTOS` (`src/lib/pedido/mensajes.ts`) para el redactor.

### Panel de contenidos (Sveltia CMS)

- `/admin/` (en `astro dev`, `/admin/index.html`). Colecciones: datos del negocio (horario, teléfono, WhatsApp), textos
  clave, productos y precios, materiales y tarifas, modelos de cubrerradiador.
- Cada «Guardar» es un commit en GitHub y el alojamiento publica en 1–2 minutos.
- `public/admin/config.yml` refleja los esquemas de `src/lib/contenido-esquemas.ts`; un test comprueba que coinciden.
- Pendiente: el repositorio definitivo (`backend.repo` en `config.yml`; las rutas suponen que `web-base/` es su raíz) y
  la app OAuth de GitHub. Sin ella también se puede entrar con un token personal de GitHub o con «Trabajar con la
  carpeta local» (Chrome/Edge), sin servidor.
- Los datos dudosos llevan `confirmado: false` (o `horario_confirmado`, `whatsapp_confirmado`): el front no los da
  por firmes ni los mete en los datos estructurados.

### Cómo probarlo de punta a punta (hecho el 28-11-2026)

1. `npm run build`.
2. Un servidor SMTP de prueba en local (cualquiera que escuche en 2525).
3. `HOST=127.0.0.1 PORT=4329 EMAIL_TRANSPORTE=smtp SMTP_HOST=127.0.0.1 SMTP_PUERTO=2525 SMTP_SEGURIDAD=ninguna EMAIL_DESTINO=… EMAIL_REMITENTE=… ALTCHA_HMAC_KEY="$(openssl rand -base64 32)" node dist/server/entry.mjs`
4. Pedir `GET /api/altcha`, resolverlo con `solveChallenge` de `altcha-lib` y mandar el formulario con una foto.

Resultado: 201 con `ENC-2811-XPM`; llegaron 2 emails (al taller con `cocina.jpg` adjunta y `Reply-To` del cliente;
acuse al cliente con el horario sacado de la colección `negocio`); el mismo reto otra vez → 400; un `Origin` ajeno →
403 (protección CSRF de Astro); `GET` → 405.

### Decisiones y por qué

- **Adaptador de Node**: es el único con el que funcionan los dos transportes pedidos (SMTP necesita Node completo;
  en Cloudflare Workers no es fiable), se prueba de punta a punta aquí y vale para cualquier alojamiento.
  `@astrojs/node` 11.1.14 pide `astro ^7.2.1`.
- **Sveltia CMS en vez de Keystatic**: Sveltia es una página estática (no obliga a meter React ni Markdoc ni rutas de
  servidor propias), es el más activo (27 issues abiertos frente a 224 de Keystatic, `investigacion/github-funcional.md`)
  y tiene la interfaz en español de España. Keystatic necesita `@astrojs/react` + `@astrojs/markdoc` y rutas de
  servidor, y su modo GitHub tiene fallos abiertos con adaptadores (Thinkmill/keystatic #1497 y #1554).
- **ALTCHA autoalojado** (`altcha-lib` 2.10, MIT, sin dependencias): prueba de trabajo firmada por el servidor, sin
  cookies ni terceros. Más campo trampa, límite por IP y retos de un solo uso.
- **Zod de Astro** (`astro/zod`): sin dependencia nueva para el esquema.
- **Astro 7.2.2 → 7.4.13**: `npm audit` marcaba 6 avisos de Astro ≤ 7.4.6, uno crítico (ejecución remota en el
  optimizador de imágenes) y otro del endpoint de imágenes de `@astrojs/node`.
