# Base técnica de la web (Astro)

Proyecto Astro 7 montado sobre **Accessible Astro Starter** (incluud/accessible-astro-starter, MIT):
menú accesible con teclado y versión móvil, enlace para saltar al contenido y SEO.

## Qué se conserva y qué se rehace
- **Se conserva:** la base técnica, `src/data/negocio.ts` (datos del negocio en un solo fichero), la
  herramienta de presupuesto de corte (`src/components/Taller.astro`, usa tyschroed/guillotine-packer)
  y la calculadora de cubrerradiador.
- **Se rehace:** todo el diseño y los textos (descartados por Daniel). Se definen en los pasos 2 y 3 del plan.

## Medición (Lighthouse móvil, 28-11-2026)
98 velocidad · 100 accesibilidad · 100 buenas prácticas · 100 SEO · LCP 1,8 s · 317 KB.

## Uso
```bash
cd megasl/web-base
npm install --ignore-scripts
npx astro build      # genera dist/
```
Para el enlace privado de claude.ai, `scripts/inline.py` mete
estilos, código y fotos en un solo HTML: `python3 scripts/inline.py dist salida.html`.
