# Plan de la web de MEGA — paso a paso (rehecho el 28-11-2026)

Cada paso tiene un entregable y una puerta: Daniel lo valida antes de pasar al siguiente. Si algo falla, se vuelve
al paso donde nació el fallo, no se parchea en el paso actual. La oficina (`oficina/`) trabaja dentro de cada paso.

| # | Paso | Entregable | Estado |
|---|---|---|---|
| 1 | **Descubrimiento**: negocio, clientes, competencia, búsquedas, objetivos | `negocio.md`, `.agents/product-marketing.md`, `investigacion/` | Hecho |
| 2 | **Estrategia**: papel de la web junto a armariosmadrid.online, qué debe conseguir y cómo se mide | `estrategia/mapa-web.md` §1 + objetivos medibles | Hecho; faltan objetivos medibles escritos |
| 3 | **Arquitectura de información**: páginas, menú, URLs, recorrido de cada producto hasta pedir precio | `estrategia/mapa-web.md`, `estrategia/recorridos.md` | Hecho |
| 4 | **Wireframes de TODAS las páginas** (en gris, móvil y escritorio): qué bloque va, en qué orden, con qué contenido y qué acción, y por qué (UX, SEO local, datos de clientes) | `estrategia/wireframes/` (portada, corte, encimeras, puertas, cubrerradiadores, presupuesto, contacto, legal) | **Pendiente. Es el siguiente paso.** La portada tiene una jerarquía, pero sin wireframe completo |
| 5 | **Contenido**: textos definitivos sobre los wireframes y plan de fotos (lista de tomas para MEGA; mientras, fotos de ejemplo con licencia) | `contenido/textos/`, `contenido/plan-fotos.md` | Textos en borrador; plan de fotos pendiente |
| 6 | **Dirección visual**: tablero de referencias, letra, color, fotografía, sistema (3 tamaños, retícula) | `diseno/gusto-daniel.md`, `diseno/DESIGN.md` | En curso: tablero votado; letra Wittgenstein; falta `DESIGN.md` |
| 7 | **Diseño de páginas**: el sistema visual aplicado a los wireframes aprobados, empezando por la portada y una página de producto; bucle con panel de críticos | `diseno/paginas/` con capturas | Pendiente (lo hecho hasta ahora fueron pruebas de dirección) |
| 8 | **Desarrollo**: Astro sobre `web-base/` (ya tiene estructura, formularios y back funcionando), CMS, emails, antispam, herramientas (plano de corte, encimera en L, cantos) | `web-base/` | Base técnica y back hechos; falta montar el diseño aprobado |
| 9 | **Pruebas**: móvil y escritorio, accesibilidad, velocidad, SEO técnico, formularios de punta a punta, prueba con 5 personas | `calidad/` | Pendiente |
| 10 | **Preparar lanzamiento**: redirecciones 301, analítica, Search Console, ficha de Google, textos legales, alojamiento | `estrategia/alojamiento.md` + lista de lanzamiento | Alojamiento propuesto; resto pendiente |
| 11 | **Demo para el negocio** (enlace privado) y **hoja para la reunión** con las preguntas pendientes | enlace + `/pendiente/` | Pendiente |
| 12 | **Después**: medir y mejorar con el bucle (`proceso.md`) | `bitacora.md` | — |

## Siguiente acción
Paso 4: wireframes en gris de todas las páginas, empezando por la portada (con la estructura propuesta a Daniel:
entrada, lo que hacemos en fotos, tu corte en un minuto, trabajos hechos, ven al almacén, pie) y la página de
encimeras. Los hace el arquitecto con evidencia; los revisa un crítico de UX; los valida Daniel. Sin color ni letra.
