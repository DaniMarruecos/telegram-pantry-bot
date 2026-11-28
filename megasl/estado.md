# Estado del proyecto — web de MEGA

Última actualización: 28-11-2026.

## Dónde estamos
**Plan rehecho paso a paso en `plan.md` (28-11-2026, tras la pregunta de Daniel "¿sabes cómo se desarrolla una web paso a
paso?").** Pasos 1-3 hechos. **Siguiente: paso 4, wireframes en gris de todas las páginas**, empezando por la portada
y encimeras. Lo hecho en diseño hasta ahora (direcciones A/B/C, portada A2 y panel de críticos, en `diseno/salto/` y
`calidad/`) cuenta como pruebas de dirección visual del paso 6, no como páginas diseñadas.

## Bucle de mejora
Montado: `proceso.md` (fases y capas), `bitacora.md` (registro), `investigacion/pendiente.md`
(preguntas abiertas) y la skill `/ciclo-megasl`.

## Pendiente de instalar
- Plugin **Website Copywriting & Positioning** (catálogo de plugins de claude.ai, autor Sergey Skripko).
  Se activa desde claude.ai; su código está solo en el catálogo.
- Skills de diseño del paso 3: se instalan cuando lleguemos a ese paso.

## Lo que ya está hecho
- Auditoría de megasl.com → `investigacion/auditoria-web-actual.md`.
- Competencia en Madrid y referentes → `investigacion/competencia.md`.
- Investigación funcional de GitHub (motor de corte, Astro, CMS) → `investigacion/github-funcional.md`.
- Skills y plugins localizados (estrategia, textos, SEO y diseño) → `investigacion/skills-y-plugins.md`.
- Base técnica de la web en Astro, medida con Lighthouse → `web-base/`.
- Informe del estudio publicado (enlace privado de Daniel): https://claude.ai/artifact/2VReUXDEZUerd5wBunrhL9

## Aprendizajes del primer intento (para hacerlo bien ahora)
- Daniel valoró el diseño y los textos del primer intento con un 1/10: fríos, técnicos, de usted,
  tipografía condensada, cajas y tablas, aspecto de formulario. Ese diseño queda descartado.
- La causa: se fabricó antes de entender el negocio y sin herramientas de diseño ni de estrategia.
- Lo que sí funcionó y se conserva: el análisis del negocio, la competencia, la medición de velocidad
  y la base técnica (Astro).

## Aprendizajes de la oficina (28-11-2026)
- Daniel ve el boceto del director de arte todavía feo. Causas: la puerta del jefe revisaba el proceso y no el
  resultado; el diseñador se puso su propia nota; las skills se instalaron por cantidad (14) y se aplicaron
  leídas, sin su método de crítica; las referencias fueron webs del sector y faltó el listón de Daniel.
- Cambios: puerta de diseño con crítica en frío y nota mínima; normas 10 y 11; Daniel da 2-3 webs de listón.

## Decisiones
- 28-11: proceso de diseño nuevo (`oficina/proceso-diseno.md`); Taste completa instalada (sin hook); sorteo de
  Impeccable por su API pública; fotos de ejemplo con licencia en la demo; red del entorno abierta.
- Astro, mantenido por Daniel con Claude.
- El orden de trabajo es el de `plan.md`.
- La demo se presentará en un enlace privado de claude.ai.
- WhatsApp de prueba en la demo: el número de Daniel (lo pone él en "Ajustes de la demo").

## Entorno de la sesión en la nube
Entorno "Estudio web MEGA" con acceso a: megasl.com, armariosmadrid.online, cdn.website-start.de
(estilos de IONOS), images.unsplash.com, cdn.pixabay.com, api.fontsource.org, cdn.jsdelivr.net y
jsonplaceholder.typicode.com (estos cinco últimos solo para compilar plantillas). Desde el 28-11: 10 webs de
referencia (ver `investigacion/referencias-diseno.md`), CDNs de Squarespace, Shopify, Wix, Google Fonts, Typekit
y suggestqueries.google.com.
