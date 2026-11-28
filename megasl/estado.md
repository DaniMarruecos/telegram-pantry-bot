# Estado del proyecto — web de MEGA

Última actualización: 28-11-2026.

## Dónde estamos
**28-11-2026, noche: Daniel cierra la sesión muy descontento.** Su juicio sobre la portada vuelta 1
(https://claude.ai/artifact/QVADTdRnnvP91ytTtcs94m, fuente `diseno/portada-v1/`): "la calidad de la web es paupérrima;
la cosa no es arreglarlo". No es una lista de fallos: es el nivel.
Lo aprovechable: negocio, búsquedas, clientes, mapa de la web, recorridos, back (presupuesto, emails, antispam, CMS),
estructura Astro en `web-base/`, plan de 12 pasos (`plan.md`), mundo visual con método Impeccable
(`diseno/mundo-visual.md`), gusto de Daniel (`diseno/gusto-daniel.md`), herramienta de corte en vivo.
**Al volver:** no enseñar nada que no esté al nivel de sus referencias (Huguet, Union, Nakagawa, Cumella). Empezar
por preguntarle qué ha visto que le parezca increíble y partir de ahí; una sola pantalla, hecha con calma, verificada
en el visor antes de enseñarla.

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

## Aprendizajes de la sesión del 28-11 (para no repetirlos)
- Demasiada cadena de agentes y demasiadas fases: el gusto se pierde entre manos.
- Se diseñó antes de tener wireframes y sin aplicar de verdad las skills; luego se parcheó según cada frase de Daniel.
- Se enseñaron cosas sin verificarlas en el visor donde Daniel las abre.
- El listón de Daniel es alto y visual: lo correcto técnicamente no basta.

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
