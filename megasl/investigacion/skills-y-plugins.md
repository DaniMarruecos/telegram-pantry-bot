# Skills y plugins localizados (28-11-2026)

Datos de GitHub (estrellas, último cambio, licencia) sacados de su API ese día.

## Estrategia, producto, textos y SEO (pasos 1 y 2)
| Herramienta | Datos | Para qué | Estado |
|---|---|---|---|
| coreyhaines31/marketingskills | 63.099★ · MIT · 26-11-2026 | `product-marketing` (contexto del negocio), `customer-research`, `competitors`, `site-architecture`, `copywriting`, `copy-editing`, `cro`, `schema`, `seo-audit` | **Copiadas en `megasl/.claude/skills/`** |
| Website Copywriting & Positioning | catálogo claude.ai | Voz de marca, diagnóstico y textos de web de pequeño negocio a partir de hechos; nunca inventa pruebas | Pendiente de activar en claude.ai |
| deanpeters/Product-Manager-Skills | 8.181★ · 13-11-2026 | Estrategia de producto, problema real, mapas de recorrido del cliente | Opcional |
| garrettjsmith/localseoskills | 156★ · MIT | Ficha de Google, páginas por servicio y zona, reseñas, datos estructurados locales | Opcional (joven) |
| AgriciDaniel/claude-seo | 32.961★ · MIT | SEO general amplio | Opcional |
| Product Management (Anthropic) | catálogo claude.ai | competitive-brief, product-brainstorming, write-spec | Opcional |
| Design (Anthropic) | catálogo claude.ai | design-critique, ux-copy, user-research, accessibility-review | Útil en el paso 5 |

## Diseño (pasos 3 a 5) — revisadas por dentro e instaladas el 28-11-2026
Instaladas en `megasl/.claude/skills/` **solo los ficheros de texto** (SKILL.md, referencias .md) y su licencia.
Ningún script copiado ni ejecutado. Repos clonados en el scratchpad de la sesión (commit entre paréntesis).

| Skill instalada | Repo (commit) · licencia | Qué aporta, en una frase | Paso | Avisos |
|---|---|---|---|---|
| `frontend-design` | anthropics/skills (e4bb5d9) · Apache-2.0 | Obliga a sacar la dirección visual del oficio del cliente y lista los tics de diseño hecho por IA (crema + serif + terracota, etiquetas en mayúsculas, 01/02/03, tarjetas iguales). | 3 (plan visual) y 4 | Ninguno. Texto puro. |
| `impeccable` | pbakaus/impeccable (2fc5e14) · Apache-2.0 (+NOTICE) | Director de arte completo: `shape`, `critique`, `audit`, `polish`, `typeset`, `quieter`…; su `craft-floor.md` es el suelo de calidad y la lista de vetos. | 3, 4 y 5 | Su lanzador (`scripts/impeccable`) descarga un binario; no está instalado. La skill tiene modo "Launcher unavailable": lee PRODUCT.md/DESIGN.md a mano. Las capturas y el detector quedan fuera. |
| `design-taste-frontend` (Taste Skill 2.5.1) | Leonxlnx/taste-skill (952435f) · MIT | Plan de página por tipo de negocio ("place" para tienda o taller con puerta abierta), reglas de fotos, copy y momentos; `references/copy-tells.md` y `photos.md` son lo más útil. | 4 (consulta) | Depende de scripts Node (`gate.mjs`, `deal.mjs`, `photos.mjs`) no instalados: úsala como guía. **Retirado su hook `Stop`** del frontmatter (ejecutaba `node gate.mjs` en cada cierre). Su regla 9 (sin número de portal, sin teléfono real) y las fotos de banco de recurso **chocan con nuestras normas**: mandan las nuestras. |
| `copy-taste` | Leonxlnx/copy-taste (8f1f602) · MIT | Textos que no suenan a IA: hoja de hechos antes de escribir, tics actuales (titulares de dos fragmentos, tiras de cifras inventadas), nunca inventar pruebas. | 2 (textos) y 5 | `scripts/slop-lint.js` no instalado. |
| `web-design-guidelines` | vercel-labs/agent-skills (5a37a63) · MIT según README (sin fichero LICENSE; nota guardada) | Revisión de código UI contra reglas de accesibilidad, foco, formularios, animación, en formato `fichero:línea`. | 5 (revisión) | Ninguno. Reglas incluidas en `references/command.md`. |
| `make-interfaces-feel-better` | jakubkrehel/make-interfaces-feel-better (6d9f2f1) · MIT | Detalles finos: radios concéntricos, alineación óptica, sombras, tipografía, iconos, estados. | 4 y 5 (pulido) | Ninguno. |
| `modern-web-guidance` | GoogleChrome/modern-web-guidance (2b4aa13) · Apache-2.0 | 200 guías de HTML/CSS/JS modernos (accesibilidad, formularios, color, rendimiento) bajo `guides/`. | 4 (front) | Su flujo principal ejecuta `npx modern-web-guidance` (descarga de npm): pedir permiso a Daniel. Sin eso, leer `guides/` a mano. |
| `emil-design-eng`, `animate`, `review-animations`, `remove-animations` | emilkowalski/skills (64eb3de) · MIT | Criterio de movimiento: cuándo animar, cuándo no, y revisión con listón alto. | 4 y 5 | Instaladas solo las de web; fuera Swift, Expo, Sonner, gestos. |
| `break-ui` | emilkowalski/skills · MIT | Probar la interfaz con datos extremos (nombres largos, campos vacíos) antes de enseñarla. | 5 | — |
| `mobile-native` | emilkowalski/skills · MIT | Ajustes para que la web se sienta bien en el móvil (toques, hover pegado, metaetiquetas). | 4 | — |
| `learn-taste` | emilkowalski/skills · MIT | Convierte las correcciones de Daniel (el 1/10) en reglas escritas con su porqué. | 3 a 5 | Escribe reglas, nunca código. |

No instaladas: UI/UX Pro Max (no estaba en la ficha), Refero (necesita su MCP), web-uplift (11★, joven).
Referencias visuales y patrones: `investigacion/referencias-diseno.md`.

## Galerías de inspiración (de Daniel)
land-book.com, recent.design, landdding.com, godly.website, styles.refero.design, supahero.io,
navbar.gallery, footer.design, cta.gallery, fontinlogo.com, 60fps.design.
Con efectos 3D y scroll (valorar con cuidado para un almacén de barrio): motionsites.ai, scrolltide.co,
3dicons.co, glass.samasante.com.
