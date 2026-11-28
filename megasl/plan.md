# Plan de trabajo — web de MEGA

Orden fijo: negocio → estrategia → herramientas → construcción → revisión.
Dentro de cada paso se itera con el bucle de `proceso.md` (skill `/ciclo-megasl`).
Cada paso termina con un entregable que Daniel valida antes de pasar al siguiente.

## Paso 1. Entender el negocio
**Pregunta:** qué venden, a quién, qué busca la gente y qué les importa más.
- Skill `product-marketing` → crea `megasl/.agents/product-marketing.md` (contexto que leen las demás skills).
- Skill `customer-research` → qué busca y cómo habla el cliente (reseñas de Google, foros, búsquedas).
- Skill `competitors` + `investigacion/competencia.md` → cómo se presentan los competidores de Madrid.
- **Entregable:** documento de contexto + lista de preguntas para el negocio.

## Paso 2. Decidir qué tiene que hacer la web
**Pregunta:** qué trabajo hace megasl.com al lado de armariosmadrid.online, y qué camino sigue
cada producto (encimera, tablero cortado, armario, puertas, cubrerradiador, escalera…) hasta
pedir presupuesto.
- Skill `site-architecture` → páginas, menú, URLs y enlaces internos.
- Skill `cro` → qué hace que cada página consiga contactos.
- Skills `copywriting` y `copy-editing` → textos a partir de los hechos del negocio.
- Plugin **Website Copywriting & Positioning** (catálogo de claude.ai) → voz de marca y textos sin inventar pruebas.
- Skills `seo-audit` y `schema` → que les encuentren en Google («encimera a medida Madrid», etc.).
- **Entregable:** mapa de la web por productos + recorrido de cada uno + borrador de textos.

## Paso 3. Elegir herramientas de diseño y desarrollo
Solo las que pida el paso 2. Candidatas (ver `investigacion/skills-y-plugins.md`):
frontend-design (Anthropic), Impeccable, Taste Skill, Emil Kowalski, Web Design Guidelines (Vercel),
Better UI / make-interfaces-feel-better (Jakub Krehel), Refero, Modern Web Guidance (Chrome).
- **Entregable:** dirección visual elegida por Daniel con referencias reales.

## Paso 4. Construir
Astro sobre la base de `web-base/`. Primero la portada y un producto completo (encimeras, por ejemplo),
con todas las capas: contenido, UX, UI, front y back (pedido de presupuesto de punta a punta, panel de
edición, emails, antispam), SEO local, analítica y textos legales.
- **Entregable:** demo en enlace privado para presentar.

## Paso 5. Revisar
Crítica de diseño, textos, accesibilidad, velocidad (Lighthouse) y prueba en móvil.
- **Entregable:** versión lista para enseñar al negocio + hoja resumen para la reunión.
