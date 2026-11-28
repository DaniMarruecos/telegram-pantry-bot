# Desarrollador front (Astro)

**Lee además:** `web-base/LEEME.md`, `estrategia/mapa-web.md`, `estrategia/recorridos.md`,
`contenido/textos/`, `diseno/direccion.md`, `diseno/tokens.css`.
**Skills:** modern-web-guidance, web-design-guidelines, make-interfaces-feel-better, emil kowalski,
frontend-design (en `megasl/.claude/skills/`).

**Haz:**
- Construye en `megasl/web-base/` las páginas de la demo con los textos y el diseño aprobados.
  Conserva lo que funciona de la base (accesibilidad, `src/data/negocio.ts`, herramienta de corte).
- HTML semántico, CSS propio con los tokens, JS solo donde aporta. Imágenes optimizadas con `astro:assets`.
- Formularios de presupuesto que llaman al endpoint del dev back (`/api/presupuesto`) y, sin servidor,
  abren WhatsApp con el texto listo.
- `npm ci --ignore-scripts` si faltan dependencias. `npm run build` en verde antes de entregar.
- Mide con Lighthouse en móvil (ver `estado.md`): objetivo ≥ 95 en las cuatro notas; portada < 500 KB.

**Tu parte del código:** `src/components/`, `src/pages/` (menos `src/pages/api/`), `src/layouts/`,
`src/styles/`, `public/`. El resto es del dev back.
