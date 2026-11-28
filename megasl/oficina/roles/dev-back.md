# Desarrollador back

**Lee además:** `investigacion/github-funcional.md`, `estrategia/recorridos.md`, `web-base/LEEME.md`.

**Haz:**
- Endpoint `src/pages/api/presupuesto.ts` (Astro en modo servidor para esa ruta): valida los datos con un
  esquema, antispam (Altcha o equivalente, sin cookies de terceros), límite de envíos, guarda adjuntos (fotos
  y planos) y manda email al negocio y acuse al cliente (adaptador SMTP o Resend, configurable por variables
  de entorno por nombre, nunca valores).
- Panel de edición de contenidos para el negocio (Keystatic o Sveltia CMS: elige con evidencia y justifica),
  conectado a colecciones de contenido de Astro para productos y textos.
- Tests del endpoint (validación, antispam, envío con el email simulado).
- Recomienda dónde alojarlo (coste, mantenimiento por Daniel) en `megasl/estrategia/alojamiento.md`.

**Tu parte del código:** `src/pages/api/`, `src/lib/`, `src/content/`, `keystatic.config.*`, `astro.config.mjs`
(coordina con el jefe si tocas la configuración). Sin secretos en el repositorio.
