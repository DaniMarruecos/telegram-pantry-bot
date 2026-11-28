# Dónde alojar la web de MEGA

Desarrollador back · 28-11-2026. Precios leídos ese día en las páginas oficiales (enlaces abajo); cambian a menudo,
así que se repasan antes de contratar. Lo dudoso va `[confirmar]`.

## Qué hay que alojar

- **La web**: HTML estático (lo que genera `npm run build` en `dist/client/`).
- **Un servidor pequeño de Node** para cuatro rutas: `/api/presupuesto` (pedidos con adjuntos y email),
  `/api/altcha` (antispam), `/api/cms/auth` y `/api/cms/callback` (entrar en el panel de contenidos).
- Se arranca con `node dist/server/entry.mjs`, que sirve también la parte estática. Un solo proceso, 512 MB de
  memoria sobran.
- **Requisito que decide**: poder enviar email por **SMTP** (puertos 465 o 587) con el buzón de megasl.com, o
  usar Resend por HTTPS.

## Lo que ya tiene MEGA (comprobado el 28-11-2026)

| Qué | Dónde | Cómo lo sé |
|---|---|---|
| Dominio megasl.com y sus DNS | IONOS (servidores `ns1122.ui-dns.*`) | Consulta DNS pública (dns.google) |
| Correo `megasl@megasl.com` | IONOS (MX `mx00.ionos.es` y `mx01.ionos.es`; SPF con `_spf-eu.ionos.com`) | Consulta DNS pública |
| Web actual | Editor de webs de IONOS | `investigacion/auditoria-web-actual.md` |

Qué plan de IONOS pagan y cuánto `[confirmar]`. Al pasar la web a otro sitio, el editor de IONOS se puede dar de baja
y ese ahorro compensa parte del alojamiento nuevo.

## Opciones

| | **A. Render (Frankfurt)** | **B. VPS de IONOS (S+)** | **C. Cloudflare Workers** |
|---|---|---|---|
| Coste al mes | **7 $ (unos 6,5 €)**: plan Hobby 0 $ + servicio Starter 7 $ (512 MB) | **5 € + IVA = 6,05 €**, más 10 € de alta | **0 €** (100.000 peticiones al día gratis) |
| Mantenimiento de Daniel | **Casi nada**: sin sistema operativo que actualizar; certificado HTTPS automático | **El servidor entero**: actualizaciones de Ubuntu, Node, Caddy (HTTPS), copias, vigilar caídas | Casi nada, pero hay que cambiar código antes (ver abajo) |
| Publicar cambios | Automático en cada `git push` (también los del panel de contenidos), 1–2 min | Hay que montar el despliegue (GitHub Actions por SSH o Coolify) | Automático en cada `git push` |
| Email por SMTP con IONOS | **Sí** en los planes de pago (465 y 587 abiertos; el 25 cerrado) | Sí | **No fiable**: los Workers no son Node completo; habría que pasar a Resend |
| Tráfico incluido | 5 GB/mes, luego 0,15 $/GB | Ilimitado | Ilimitado para lo estático |
| Disco para guardar copia de adjuntos | No (se pierde en cada despliegue; los adjuntos van en el email) | Sí (`ADJUNTOS_DIR`) | No (haría falta R2) |
| Cambios en el código | Ninguno: ya está hecho para Node | Ninguno | Cambiar el adaptador a `@astrojs/cloudflare`, el email a Resend, y el límite de envíos y los retos usados a KV o Durable Objects |
| Dónde están los datos | Frankfurt (Alemania); empresa de EE. UU. con contrato de encargo de tratamiento `[confirmar en la revisión legal]` | Alemania o España, empresa europea, mismo proveedor que el dominio y el correo | Red mundial de Cloudflare (EE. UU.) |

Descartadas: **Hetzner CX23** (5,99 €/mes) limita desde junio de 2026 la creación de servidores a clientes nuevos y no
está disponible; **Vercel Hobby** no admite uso comercial; **Railway** no deja SMTP fuera del plan Pro.

## Recomendación: A, Render en Frankfurt, con el dominio y el correo donde están

1. **Es lo que menos trabajo le da a Daniel.** No hay servidor que actualizar ni certificado que renovar. Un
   despliegue fallido no tumba la web: Render sigue sirviendo la versión anterior y deja volver atrás con un clic.
2. **Encaja con el panel de contenidos.** El negocio cambia un precio en `/admin/`, eso es un commit en GitHub y
   Render publica solo. Nadie tiene que entrar en un servidor.
3. **El email sale del buzón que ya pagan**, por SMTP de IONOS, sin otro proveedor ni registros DNS nuevos.
4. **El código ya está hecho para esto** (adaptador de Node) y probado de punta a punta.
5. **Coste razonable**: unos 6,5 €/mes, casi lo mismo que el VPS y sin sus horas de mantenimiento.

La **B (VPS de IONOS)** es la alternativa si MEGA quiere todo con un solo proveedor y factura española, o si el tráfico
pasa de 5 GB/mes. Cuesta lo mismo, pero suma 1–2 horas al mes de Daniel y alguna urgencia.
La **C (Cloudflare)** queda para más adelante si el coste importa más que el trabajo de adaptar el código.

### Cuánto tráfico son 5 GB

La portada medida pesa 317 KB (`web-base/LEEME.md`). Con fotos reales calculo unos 0,5–1 MB por visita `[estimación]`:
de 5.000 a 10.000 visitas al mes dentro de lo incluido. Pasarse 10 GB costaría 1,5 $. Se revisa con los datos de
analítica del primer mes.

## Dominio: se queda en IONOS

- No se traslada el dominio. Solo se cambian dos registros DNS en el panel de IONOS:
  - `www` → CNAME al nombre que da Render (`<servicio>.onrender.com`).
  - `megasl.com` (raíz) → el registro A que indique Render al añadir el dominio `[confirmar en el panel de Render]`.
- **No se tocan los registros MX ni el SPF**: el correo sigue igual.
- Antes de cambiar el DNS, la web nueva se prueba en su dirección `onrender.com`. Para que el formulario funcione en esa
  dirección hay que añadirla a `security.allowedDomains` de `astro.config.mjs`.

## Correo de los pedidos

**Recomendado: SMTP del correo de IONOS** (`EMAIL_TRANSPORTE=smtp`).
- Servidor `smtp.ionos.es`, puerto 465 con SSL/TLS (o 587 con STARTTLS si el 465 falla). Usuario: la dirección completa;
  contraseña: la de ese buzón ([IONOS Ayuda](https://www.ionos.es/ayuda/correo/temas-generales/datos-necesarios-para-configurar-clientes-de-correo/)).
- **El remitente tiene que ser de @megasl.com**: IONOS rechaza remitentes de otro dominio desde el 29-01-2024
  ([IONOS Help](https://www.ionos.com/help/email/general-topics/ionos-mail-server-details-for-imap-pop3-and-smtp/)).
- Mejor un buzón solo para la web (p. ej. `web@megasl.com`) que usar el de la tienda: si cambian la contraseña de
  `megasl@megasl.com`, la web sigue enviando. Si su plan incluye buzones libres `[confirmar]`.
- Límite de IONOS: 500 correos por hora con un buzón de más de 30 días (50/h la primera semana)
  ([IONOS Ayuda](https://www.ionos.es/ayuda/correo/temas-generales/restricciones-en-el-envio-masivo-de-correos)).
  Cada pedido gasta 2 (aviso al taller y copia al cliente): sobra.
- Los pedidos llegan a `megasl@megasl.com` (`EMAIL_DESTINO`); «Responder» contesta directamente al cliente.

**Alternativa: Resend** (`EMAIL_TRANSPORTE=resend`): 0 $ hasta 3.000 correos al mes y 100 al día
([resend.com/pricing](https://resend.com/pricing)). Pide añadir en IONOS los registros DKIM y SPF que da Resend. Útil si
algún día el alojamiento bloquea SMTP.

## Panel de contenidos

- Cuesta 0 €: Sveltia CMS es libre (MIT) y guarda en GitHub.
- Hace falta una app OAuth de GitHub (gratis) con la dirección de vuelta `https://www.megasl.com/api/cms/callback`, y sus
  dos claves en Render (`GITHUB_OAUTH_CLIENT_ID`, `GITHUB_OAUTH_CLIENT_SECRET`).
- Quien edite necesita una cuenta de GitHub con permiso de escritura en el repositorio. Quién lo hará en MEGA
  `[confirmar]`. Si nadie, Daniel hace los cambios cuando se los pidan.

## Coste total al mes (opción A)

| Concepto | Coste |
|---|---|
| Render Starter (Frankfurt) | 7 $ (unos 6,5 €) |
| Dominio y correo IONOS | Lo que ya pagan `[confirmar]` |
| Email de pedidos (SMTP IONOS) | 0 € |
| Panel de contenidos (Sveltia + GitHub) | 0 € |
| Antispam (ALTCHA autoalojado) | 0 € |
| **Total nuevo** | **unos 6,5 €/mes**, menos la baja del editor de webs de IONOS |

## Trabajo de Daniel al mes (opción A)

- Revisar que llegan los pedidos (el registro de Render muestra `presupuesto.enviado` sin datos personales).
- Cada 3 meses: actualizar dependencias (`npm update`), pasar `npm test` y `npm run build`, y publicar. Unos 30 minutos.
- Si Render avisa de un despliegue fallido: mirar el registro, corregir y volver a subir. La web sigue en pie mientras.

## Pasos para publicar (cuando Daniel dé el visto bueno)

1. Repositorio propio para la web, con `web-base/` como raíz `[confirmar nombre]`.
2. Render → New Web Service → ese repositorio, región Frankfurt, plan Starter.
   Build: `npm ci --ignore-scripts && npm run build` · Start: `npm run serve` · Node 24.
3. Variables de entorno en Render, por nombre (lista en `web-base/LEEME.md`, sección Back). `PROXY_SALTOS=1`.
4. Probar un pedido real en la dirección `onrender.com` (con esa dirección añadida a `allowedDomains`).
5. Cambiar los dos registros DNS en IONOS. Esperar al certificado HTTPS de Render.
6. Dar de baja el editor de webs de IONOS cuando la web nueva lleve una semana funcionando.

## Fuentes (leídas el 28-11-2026)

- Render: [precios](https://render.com/pricing), [regiones](https://render.com/docs/regions),
  [SMTP en Render](https://render.com/articles/can-i-send-email-over-smtp-from-render), [plan gratis](https://render.com/docs/free).
- IONOS: [VPS](https://www.ionos.es/servidores/vps), [datos SMTP](https://www.ionos.es/ayuda/correo/temas-generales/datos-necesarios-para-configurar-clientes-de-correo/),
  [límites de envío](https://www.ionos.es/ayuda/correo/temas-generales/restricciones-en-el-envio-masivo-de-correos).
- Hetzner: [ajuste de precios de 15-06-2026](https://docs.hetzner.com/general/infrastructure-and-availability/price-adjustment),
  [disponibilidad de CX23](https://www.cloudhim.com/pricing-costs/hetzner-cx22-pricing-2026).
- Cloudflare Workers y SMTP: [nodemailer en Workers](https://pmil.me/en/posts/nodemailer-in-workers),
  [límites de SMTP en Workers](https://tinbox.dev/blog/smtp-relay-from-cloudflare-workers).
- Railway: [red saliente](https://docs.railway.com/networking/outbound-networking). Resend: [precios](https://resend.com/pricing).
- Adaptadores: `@astrojs/node` 11.1.14 pide `astro ^7.2.1`; `@astrojs/cloudflare` 14.4.9 pide `astro ^7.4.0` y `wrangler`
  (registro de npm).
