# Selección de proyectos open source: web de pedidos de corte y canteado (MEGA SL)

Fecha de los datos: 2026-11-26. Estrellas, último push, licencia e issues abiertos salen de la API de búsqueda de GitHub (`gh api search/repositories`) ese mismo día. Las funcionalidades salen de los README y la documentación oficial (fetch del día). "Issues" cuenta issues + PRs abiertos, que es lo que devuelve la API.

Supuestos del caso:
- El servicio principal se hace en seccionadora o escuadradora, así que el plan de corte tiene que ser de **guillotina** (cortes de lado a lado). Un plan sin guillotina (MaxRects, nesting libre) puede salir bien en pantalla y no poder cortarse.
- Melamina con decorado de veta: la pieza **no puede rotar**. Liso o DM sin veta: sí puede. La rotación se decide **por pieza**, no para todo el pedido.
- El precio es orientativo. El taller confirma después. Al principio puede no haber pago online.
- Lo mantiene un negocio pequeño: pocas piezas móviles, hosting de 0-10 €/mes y nada que pida un sysadmin.

---

## 1. Optimización de corte / nesting

| Repo | ★ | Último push | Licencia | Issues | Para qué serviría aquí | Veredicto |
|---|---|---|---|---|---|---|
| **fontanf/packingsolver** | 340 | 2026-11-26 | MIT | 2 | Solver C++ "estado del arte". El modo `rectangleguillotine` incluye: `cut_thickness` (kerf), `oriented` **por pieza** (veta), `trims` (saneado de bordes), varios formatos de tablero con coste y stock, retales (`bin-packing-with-leftovers`), defectos, nº de etapas (2/3), tipo de corte y orientación del primer corte. Ya trae un **módulo WASM** (Emscripten, Web Worker, API `solve()` y `Session` con `poll()` para mejorar en vivo) y un paquete Python (`pip install packingsolver`). Es el motor que usa OpenCutList 7. | **Sí. Motor principal.** Pegas: no hay paquete npm, así que hay que compilar el WASM con emscripten en CI. El WASM usa hilos (`SharedArrayBuffer`) y necesita las cabeceras `COOP: same-origin` + `COEP: require-corp`, que conviene limitar a la ruta del configurador porque rompen iframes y recursos de terceros. Alternativa: ejecutarlo en servidor con el paquete Python. |
| lairdubois/lairdubois-opencutlist-sketchup-extension (OpenCutList) | 630 | 2026-11-23 | **GPL-3.0** | 20 | Extensión de SketchUp (Ruby) con despiece, cantos, veta, etiquetas y diagramas en SVG/DXF. Desde la 7.0 (2025-09) su motor es PackingSolver. | **No como dependencia** (GPL y atada a SketchUp). **Sí como referencia** de UX y como **formato de importación**: muchos carpinteros ya diseñan en SketchUp con OCL y exportan CSV. Aceptar ese CSV es una ventaja comercial directa. |
| gbrzeczek/sheetsolver | 1 | 2026-10-31 | MIT | 0 | Port a Rust del solver de guillotina de packingsolver, con API web y UI. Dice reproducir sus planes. | **Vigilar.** Tiene un mes y una estrella. Podría acabar dando un WASM sin hilos y más fácil de servir. Hoy es inmaduro. |
| tyschroed/guillotine-packer | 36 | 2024-09-26 | MIT | 15 | Librería npm en TS con guillotina y `kerfSize`. Prueba todas las estrategias y se queda con la mejor. | **Plan B o vista previa instantánea.** `allowRotation` es **global**, no por pieza, así que mezclar piezas con veta y sin veta exige un fork (el código es pequeño). Heurística simple: aprovecha peor que packingsolver. Lleva 2 años parada. |
| bozokopic/opcut | 187 | 2025-03-23 | **GPL-3.0** | 6 | Python + C. Guillotina, `cut_width` y `can_rotate` por pieza, varios paneles. Trae API REST y SPA. | **Descartar en el navegador** (GPL). En servidor sí se puede usar, porque ejecutar no es distribuir, pero packingsolver hace lo mismo y mejor con MIT. |
| JeroenGar/gdrr-2bp | 49 | 2026-11-24 | MIT | 4 | Rust, guillotina, tableros de varios tamaños, rotación, límite de etapas. Implementación de un artículo de investigación (EJOR). | **No.** No documenta kerf ni rotación por pieza, solo tiene CLI y no hay WASM listo. |
| nlinker/guillotine-cutting-2d | 30 | 2026-08-31 | LGPL-2.1 | 0 | Algoritmo evolutivo en Rust para guillotina con tableros iguales. | **No.** Nicho, sin kerf documentado. |
| rmzlb/gomory | 4 | 2025-09-17 | MIT | 0 | App Next.js con guillotina de 2 etapas (NFDH), kerf y exporta PDF/SVG. | **No.** Es una app, no una librería ("API coming soon"), y la heurística es básica. |
| pelletier197/Panelizer | 25 | 2026-11-20 | MIT | 1 | Diseñador 3D de muebles de tablero que corre en el navegador. Respeta veta y kerf y avisa si falta stock. Creado en 2026-07. | **Referencia para la fase 2** (leer el código), no como dependencia. |
| RajwanYair/WoodworkingShop | 38 | 2026-11-23 | MIT | 56 | Planificador de muebles con React + R3F. Optimizador MaxRects/guillotina, exporta PDF/DXF/G-code. Creado en 2026-04 y con 1.069 commits. | **Solo referencia.** Mucho volumen para lo joven que es y la base de su optimizador es MaxRects. No conviene depender de él. |
| soimy/maxrects-packer | 251 | 2026-10-15 | MIT | 0 | Empaquetado MaxRects pensado para sprites. `padding` hace de kerf y la rotación es global. | **No para la seccionadora:** no genera guillotina. Valdría para nesting rectangular en **CNC** (la fresadora no necesita guillotina) si algún día se ofrece. |
| mapbox/potpack | 355 | 2026-06-18 | ISC | 1 | Mete rectángulos en una sola caja casi cuadrada para atlas de sprites. | **No.** Sin tablero fijo, sin kerf y sin guillotina. |
| secnot/rectpack | 568 | 2021-11-24 | Apache-2.0 | 42 | Python con algoritmos Guillotine/MaxRects/Skyline. | **No.** Abandonado y sin kerf. |
| juj/RectangleBinPack | 1000 | 2023-09-25 | (dominio público, sin SPDX) | 14 | Implementaciones de referencia en C++ (Guillotine, MaxRects). | **No.** Útil para leer, pero no tiene kerf ni restricciones reales. |
| jakesgordon/bin-packing | 684 | 2018-08-09 | MIT | 8 | Árbol binario para sprites CSS. | **No.** Abandonado y sin kerf. |
| olragon/binpackingjs | 193 | 2026-05-14 | MIT | 3 | Bin packing 2D/3D genérico. | **No.** Sin guillotina ni kerf. |
| Jack000/SVGnest | 2623 | 2024-02-01 | MIT | 92 | Nesting de formas irregulares en el navegador (NFP + algoritmo genético). | **No.** Pensado para láser/CNC con formas libres y lento con rectángulos. No hace guillotina. |
| Jack000/Deepnest / deepnest-next/deepnest | 1193 / 220 | 2020-07-07 / 2026-11-22 | sin licencia / MIT | 186 / 29 | App de escritorio (Electron) para nesting irregular. La reescritura `deepnest-next/deepnest-next` es **AGPL-3.0**. | **No.** Es escritorio y formas irregulares. Tener en cuenta lo de AGPL. |
| JeroenGar/sparrow + jagua-rs | 465 / 228 | 2026-11-26 | MIT / MPL-2.0 | 12 / 3 | Nesting irregular de última generación en Rust, con demo WASM. | **No ahora.** Solo tiene sentido si se ofrece CNC de piezas curvas. |
| kacperwyczawski/autocut | 3 | 2026-11-10 | **AGPL-3.0** | 0 | Optimizador de paneles en el navegador. | **No.** AGPL y muy poco uso. |
| sbnedkov/cutlist | 7 | 2023-02-11 | GPL-2.0 | 10 | Web de planes de corte. | **No.** GPL y parado. |
| google/or-tools | 14463 | 2026-11-26 | Apache-2.0 | 151 | Modelar el problema a mano con CP-SAT. | **No.** Excesivo: packingsolver ya resuelve justo este problema. |

**Conclusión de la categoría:** solo **packingsolver** cumple los cuatro requisitos a la vez (guillotina, kerf, rotación bloqueada por pieza y varios formatos de tablero o retales) con licencia permisiva y mantenimiento activo. Para el primer render se puede usar `guillotine-packer` mientras el WASM carga o mejora la solución, pero no hace falta. **Las coordenadas de salida no requieren librería:** el certificado CSV de packingsolver ya trae el árbol de cortes (tablero, nodos, x, y, ancho, alto, nivel de corte), así que el SVG se dibuja directamente y la longitud de corte sale de ahí.

---

## 2. Visualización 2D/3D, planos y exportación CNC

| Repo | ★ | Último push | Licencia | Issues | Para qué sirve aquí | Veredicto |
|---|---|---|---|---|---|---|
| mrdoob/three.js | 119475 | 2026-11-26 | MIT | 399 | Motor 3D base. | **Sí (fase 2).** |
| pmndrs/react-three-fiber | 33963 | 2026-10-21 | MIT | 28 | three.js declarativo en React. Encaja como isla de Astro con `client:visible`. | **Sí (fase 2)** si la UI es React. |
| pmndrs/drei | 10203 | 2026-11-17 | MIT | 152 | Utilidades de R3F: OrbitControls, Environment, texturas, medidas en HTML y sombras de contacto. | **Sí (fase 2).** |
| threlte/threlte | 3367 | 2026-11-26 | MIT | 66 | Equivalente a R3F para Svelte. | Solo si se elige SvelteKit. |
| Tresjs/tres | 3797 | 2026-11-26 | MIT | 93 | Equivalente a R3F para Vue. | Solo si se elige Nuxt. |
| google/model-viewer | 8360 | 2026-11-18 | Apache-2.0 | 122 | Web component para enseñar un glTF con AR. | **Opcional:** para enseñar muestras o trabajos en 3D sin configurador. No sirve para configuración paramétrica. |
| BabylonJS/Babylon.js | 26457 | 2026-11-26 | Apache-2.0 | 32 | Motor 3D completo. | **No.** Más pesado y con menos ecosistema para islas React que R3F. |
| furnishup/blueprint3d | 2006 | 2021-01-20 | MIT | 102 | Planificador de interiores en 3D. | **No.** Abandonado y de otro dominio (habitaciones). |
| cvdlab/react-planner | 1493 | 2024-04-20 | MIT | 104 | Planos 2D/3D de viviendas. | **No.** Parado y de otro dominio. |
| sgenoud/replicad | 727 | 2026-11-06 | MIT | 37 | CAD B-rep (OpenCascade en WASM) en el navegador. Exporta STEP/STL. | **No.** El WASM pesa megas y un frente de armario no necesita B-rep. |
| jscad/OpenJSCAD.org | 3284 | 2026-11-07 | MIT | 146 | CAD por código (CSG). | **No.** Mismo motivo. |
| konvajs/konva | 15019 | 2026-11-25 | MIT (NOASSERTION en la API) | 3 | Canvas 2D interactivo (arrastrar, zoom). | **Solo si** el cliente va a recolocar piezas a mano. Para pintar el plan basta con SVG generado por React. |
| svgdotjs/svg.js | 11965 | 2026-08-04 | MIT | 4 | Manipulación de SVG. | **No hace falta:** React/JSX ya genera SVG. |
| fabricjs/fabric.js | 31572 | 2026-11-24 | MIT | 465 | Editor canvas. | **No.** Innecesario. |
| dxfjs/writer (`@tarikjabiri/dxf`) | 126 | 2026-11-14 | MIT | 18 | Generador DXF en TS. | **Sí,** para exportar plano o mecanizados al CNC del taller. |
| microsoft/maker.js | 2050 | 2026-10-29 | Apache-2.0 | 73 | Modelado 2D para CNC/láser: offsets, cajeados, taladros. Exporta DXF/SVG/PDF. | **Sí (fase 2)** si se generan mecanizados (bisagras de cazoleta, taladros de sistema 32). |
| tarikjabiri/js-dxf (npm `dxf-writer`) | 201 | 2024-03-12 | MIT | 4 | Escritor DXF sencillo. | Alternativa estable pero parada. Mejor dxfjs/writer, que es del mismo autor y está activo. |
| gdsestimating/dxf-parser | 563 | 2024-06-20 | MIT | 42 | Leer DXF. | **No ahora.** Solo si se aceptan piezas no rectangulares en DXF. |
| pmndrs/zustand | 59012 | 2026-11-23 | MIT | 2 | Estado compartido: lista de piezas → optimizador → precio → 3D. | **Sí** (1 kB). |
| theatre-js/theatre | 13123 | 2024-08-14 | Apache-2.0 | 141 | Editor de animación 3D. | **No.** Parado y no necesario. |

**Fase 2 (configurador de armario y frentes):** no existe un configurador de muebles open source que valga como base. La búsqueda ("furniture/wardrobe/closet configurator", "cabinet designer") solo devuelve demos de 0 a 9 estrellas. Lo razonable es escribir un **modelo paramétrico propio** (ancho, alto, fondo, módulos, baldas, cajones, frentes) que produzca **la misma lista de piezas** que el editor manual. Así reutiliza el optimizador, el precio y el pedido, y R3F se limita a pintar. Panelizer (MIT) sirve de referencia de código.

---

## 3. Base de la web

| Repo | ★ | Último push | Licencia | Issues | Encaje | Veredicto |
|---|---|---|---|---|---|---|
| **withastro/astro** | 64235 | 2026-11-26 | MIT (la API dice NOASSERTION por varios ficheros de licencia; Astro confirma MIT) | 132 | Pensado para webs de contenido. Las páginas salen en HTML estático con 0 KB de JS y la herramienta va como **isla** React/Svelte/Vue (`client:visible`). Content Collections para el catálogo. Endpoints o acciones de servidor con adapter (Cloudflare, Node, Netlify). Desde 2026-01-16 es de **Cloudflare**, sigue con MIT y sin atarse a un proveedor. | **Sí. Base recomendada.** |
| vercel/next.js | 143744 | 2026-11-26 | MIT | 4152 | App completa con RSC. Hidrata más JS por defecto. Fuera de Vercel funciona, pero con más fricción. **El plan Hobby de Vercel no admite uso comercial** (hay que ir a Pro, unos 20 $/mes). | **Solo si se usa Payload**, que es nativo de Next. |
| sveltejs/kit | 20928 | 2026-11-26 | MIT | 936 | Muy ligero, buena DX. Threlte cubre el 3D. | **Alternativa válida**, con menos ecosistema (shadcn-svelte y bits-ui existen, pero son más pequeños). |
| nuxt/nuxt | 61108 | 2026-11-26 | MIT | 484 | Equivalente en Vue. Tres para el 3D. | Válido solo si quien mantiene sabe Vue. |
| remix-run/react-router (v7, ex-Remix) | 56654 | 2026-11-24 | MIT | 192 | Orientado a aplicaciones. | **No.** El sitio es sobre todo contenido. |
| QwikDev/qwik | 22074 | 2026-11-26 | MIT | 189 | Resumability. | **No.** Ecosistema pequeño. |
| solidjs/solid-start | 5928 | 2026-11-18 | MIT | 4 | Rápido. | **No.** Ecosistema pequeño. |
| TanStack/router (Start) | 15376 | 2026-11-26 | MIT | 847 | App full-stack con tipos. | **No.** Más orientado a apps. |
| withastro/starlight | 9661 | 2026-11-26 | MIT | 25 | Webs de documentación. | **No** (otro caso de uso). |

**Por qué Astro:** casi todo el sitio es contenido (servicios, decorados, trabajos, contacto, SEO local en Madrid) y se sirve como HTML estático desde CDN, gratis en Cloudflare Pages. El único trozo pesado es el configurador, que se carga como isla solo en su ruta. Las cabeceras COOP/COEP del WASM se pueden aplicar **solo a esa ruta** (`_headers` de Cloudflare o un middleware).

---

## 4. Comercio y pedidos con precio calculado

| Repo | ★ | Último push | Licencia | Issues | ¿Precio calculado + metadatos por línea? | Veredicto |
|---|---|---|---|---|---|---|
| **Backend propio + Stripe Checkout** (stripe/stripe-node) | 4580 | 2026-11-26 | MIT (SDK) | 51 | Sí. Checkout acepta `line_items[].price_data.unit_amount` en línea, sin crear productos. Las piezas y cantos se guardan en BD propia y en Stripe solo va el `order_id` en `metadata`, que tiene límites de tamaño. | **Sí. Recomendado.** El precio lo **recalcula el servidor** con la misma función TS que el cliente (nunca se confía en el precio que llega del navegador). |
| medusajs/medusa (v2) | 37436 | 2026-11-26 | MIT (core; Enterprise Edition aparte) | 121 | Sí. Se envuelve `addToCartWorkflow` en un workflow propio con `unit_price` calculado. La línea admite `metadata`, y la documentación oficial trae una guía "Custom Item Price". | **Solo si** además se venden productos de catálogo (herrajes, tableros enteros) con carrito, cuentas y stock. Necesita Node + Postgres (+ Redis), un servidor de unos 10-20 €/mes y mantenimiento. |
| vendurehq/vendure | 8622 | 2026-11-26 | **GPL-3.0** desde v3.0 (2024-07) o comercial | 216 | Es el que mejor encaja conceptualmente: `OrderItemPriceCalculationStrategy` + campos personalizados en `OrderLine`, que es justo el caso de "configurador de producto" que pone su documentación. | **Viable pero pesado** (NestJS + Postgres). Con GPL, operar tu propia tienda no es distribuir, así que no obliga a publicar código. Aun así, con la v2.3 (MIT) congelada, conviene tener en cuenta la licencia. |
| saleor/saleor | 23610 | 2026-11-23 | BSD-3-Clause | 317 | Sí, mediante el campo `price` en `checkoutLinesAdd`, **solo desde una App con permiso `HANDLE_CHECKOUTS`**. | **No.** Python + GraphQL + dashboard aparte: demasiada infraestructura para un almacén. |
| Shopify/hydrogen | 2185 | 2026-11-26 | MIT (el framework; la plataforma es SaaS de pago) | 92 | El storefront no puede fijar un precio arbitrario por línea. Los rodeos (draft orders, Functions de Cart Transform) añaden fricción y cuota mensual. No lo he comprobado en detalle por plan. | **No.** |
| vercel/commerce | 14307 | 2026-10-19 | MIT | 1 | Plantilla Next.js para Shopify. | **No** (hereda lo de Shopify). |
| evershopcommerce/evershop | 10567 | 2026-11-22 | **GPL-3.0** | 115 | E-commerce en TS. | **No.** Menos maduro. |
| woocommerce/woocommerce | 10610 | 2026-11-26 | **GPL-2.0** | 1424 | Calculadoras de precio mediante plugins (muchos de pago). | **No** para una herramienta a medida: obliga a mantener WordPress y plugins. |
| spree / solidus / Sylius / bagisto / PrestaShop | 15855 / 5347 / 8578 / 28422 / 9268 | activos | BSD-3 / BSD-3 / MIT / MIT / OSL (NOASSERTION) | — | Ruby o PHP. | **No.** Otro stack y demasiado para este caso. |
| mollie/mollie-api-node | 297 | 2026-08-20 | BSD-3-Clause | 15 | Pasarela europea con Bizum en España (comprobar en el contrato). | Alternativa a Stripe. |

**Recomendación:** al principio **no hace falta una plataforma de e-commerce**. El flujo real es: el cliente arma el pedido, ve el precio orientativo, el pedido entra en una BD y llega un email al taller, el taller revisa y confirma, y el pago se cierra después (Stripe Checkout con importe dinámico, transferencia o en tienda). En España también se usa mucho el TPV virtual del banco (Redsys); no es un repo de GitHub, pero sí una opción. Medusa solo compensa si se monta una tienda de producto.

---

## 5. CMS (decorados, trabajos, precios)

| Repo | ★ | Último push | Licencia | Issues | Encaje | Veredicto |
|---|---|---|---|---|---|---|
| **Thinkmill/keystatic** | 2535 | 2026-11-17 | MIT | 224 | CMS basado en git: el contenido vive como YAML/JSON/MD en el repo. Integración oficial con Astro, admin en `/keystatic`, sin BD, coste 0. Permite definir colecciones `decorados` (código, marca, foto, grosores, precio/m²) y `cantos`, y un singleton `tarifas`. | **Sí (stack A).** Cada edición es un commit y un rebuild (~1 min), suficiente para un catálogo que cambia poco. |
| sveltia/sveltia-cms | 3117 | 2026-11-26 | MIT | 27 | Sucesor de Decap: git, UI moderna, muy activo y con pocas issues. Configuración compatible con Decap. | **Sí. Alternativa a Keystatic** (no depende del framework). |
| decaporg/decap-cms | 19506 | 2026-11-25 | MIT | 392 | Git-CMS clásico (ex Netlify CMS). | **No.** Sveltia es mejor y compatible. |
| payloadcms/payload | 46022 | 2026-11-26 | MIT | 1757 | CMS y framework de aplicación dentro de Next.js, con Postgres/SQLite, colección `pedidos` y estados en el mismo admin, subidas de imágenes y control de acceso. Comprado por **Figma** (2025-06): el repo sigue en MIT y activo, y el adaptador `@payloadcms/figma` **no** es MIT. | **Sí (stack B)** si se quiere un backoffice con pedidos. 1.757 issues abiertas: es grande. |
| directus/directus | 38689 | 2026-11-26 | **No OSI:** BSL 1.1 y desde v12 "MSCL" source-available, gratis por debajo de 5 M$ de facturación y 50 empleados | 356 | Pone un admin sobre cualquier BD SQL. | **Con reservas.** MEGA SL probablemente entra en la exención, pero la licencia ya ha cambiado dos veces y desde v12 pide registration keys. |
| strapi/strapi | 73556 | 2026-11-26 | MIT (CE) + EE | 637 | Headless CMS en Node con BD. | **No.** Hace falta servidor y BD solo para el catálogo. Payload cubre lo mismo con mejor DX. |
| sanity-io/sanity | 6407 | 2026-11-26 | MIT (Studio); los datos van en Content Lake SaaS | 374 | Excelente editor. | **No.** Los datos quedan en SaaS con tiers. Para un negocio pequeño es una dependencia externa que no hace falta. |
| tinacms/tinacms | 13893 | 2026-11-26 | Apache-2.0 | 495 | Git-CMS con edición visual, depende de Tina Cloud. | **No.** Keystatic o Sveltia hacen lo mismo sin servicio externo. |
| pocketbase/pocketbase | 61577 | 2026-10-26 | MIT | 1 | Backend en un solo binario Go: SQLite, admin UI, auth, ficheros y API. | **Opción interesante** para pedidos y catálogo en un VPS de 4-5 €. Aún está **pre-1.0** (puede haber cambios incompatibles). |
| keystonejs/keystone | 9996 | 2026-11-25 | MIT | 151 | CMS GraphQL. | **No.** Menos tracción que Payload. |

---

## 6. Piezas de apoyo

| Repo | ★ | Último push | Licencia | Issues | Uso aquí | Veredicto |
|---|---|---|---|---|---|---|
| mholt/PapaParse | 13605 | 2026-11-12 | MIT | 230 | Importar CSV de piezas: del cliente, de OpenCutList o de otros optimizadores. | **Sí.** |
| catamphetamine/read-excel-file | 330 | 2026-11-19 | MIT | 8 | Leer .xlsx con esquema estricto. Mucho más ligero que SheetJS. | **Sí** para importar Excel. |
| SheetJS/sheetjs | 36337 | 2024-04-18 (en GitHub) | Apache-2.0 | 133 | Lee y escribe cualquier formato. **Ojo:** el repo de GitHub está congelado y el paquete `xlsx` de npm se quedó en 0.18.5, versión antigua con avisos de seguridad. La fuente oficial es `cdn.sheetjs.com` (0.20.3). | **Solo si** hace falta .xls antiguo u .ods, y siempre instalado desde su CDN. |
| exceljs/exceljs | 15528 | 2025-01-21 | MIT | 832 | Leer y escribir xlsx. | **No.** Parado, con muchas issues y pesado. |
| colinhacks/zod | 44441 | 2026-11-22 | MIT | 133 | Un solo esquema `Pieza`/`Pedido` compartido por cliente y servidor (largo, ancho, cantidad, veta, cantos por lado, límites del tablero). | **Sí.** |
| open-circle/valibot | 9108 | 2026-11-21 | MIT | 248 | Lo mismo que Zod con menos peso en el bundle. | Alternativa si se quiere apurar el tamaño. |
| react-hook-form/react-hook-form | 44928 | 2026-11-26 | MIT | 6 | Formularios de pedido y contacto. | **Sí** (React). |
| TanStack/table | 28634 | 2026-11-24 | MIT | 95 | Tabla editable de piezas, headless. | **Opcional.** Una tabla propia puede bastar. |
| Pagefind/pagefind | 5585 | 2026-11-26 | MIT | 129 | Búsqueda estática generada en el build y sin servidor. Hay integración con Astro (`shishkin/astro-pagefind`, 570★). | **Sí** para buscar en decorados y trabajos. Para filtrar decorados por marca o color dentro del configurador basta JS plano. |
| oramasearch/orama | 10620 | 2026-10-18 | Apache-2.0 (la API dice NOASSERTION) | 38 | Búsqueda en memoria en el navegador. | **No hace falta** con Pagefind. |
| meilisearch/meilisearch | 60020 | 2026-11-26 | MIT (CE) + BUSL (EE) | 320 | Servidor de búsqueda. | **No.** Un servidor más para unos cientos de decorados. |
| typesense/typesense | 27179 | 2026-11-24 | **GPL-3.0** | 948 | Servidor de búsqueda. | **No.** |
| Leaflet/Leaflet | 45998 | 2026-11-25 | BSD-2-Clause | 208 | Mapa de "cómo llegar" con OpenStreetMap. | **Opcional.** Basta una imagen estática con enlace a Google Maps u OSM, que no carga JS ni cookies. |
| maplibre/maplibre-gl-js | 12186 | 2026-11-26 | BSD-3 | 315 | Mapas vectoriales. | **No.** Excesivo. |
| umami-software/umami | 40402 | 2026-11-26 | MIT | 141 | Analítica sin cookies, autoalojable. | **Sí** (o Cloudflare Web Analytics, que es gratis si se aloja allí). |
| plausible/analytics | 29945 | 2026-11-26 | **AGPL-3.0** | 53 | Analítica sin cookies. | Usar el SaaS no plantea problema. Autoalojarlo sin modificar también es legal, pero Umami (MIT) es más simple. |
| rybbit-io/rybbit | 13363 | 2026-11-23 | **AGPL-3.0** | 214 | Analítica. | **No** (AGPL y más joven). |
| pdfme/pdfme | 5097 | 2026-11-20 | MIT | 66 | PDF de presupuesto a partir de **plantillas con diseñador WYSIWYG**: el negocio puede cambiar el diseño. | **Sí** para el presupuesto. |
| diegomura/react-pdf | 16864 | 2026-11-26 | MIT | 339 | PDF con componentes React: tabla de piezas + SVG del plan de corte. Pesa ~1,5 MB y se carga en diferido. | **Sí**, como alternativa a pdfme si se quiere el plan de corte dentro del PDF. |
| bpampuch/pdfmake | 12368 | 2026-11-24 | MIT (la API dice NOASSERTION) | 202 | PDF declarativo. Admite SVG. | Válido. Elegir solo uno entre pdfme, react-pdf y pdfmake. |
| parallax/jsPDF + simonbengtsson/jsPDF-AutoTable | 31318 / 2546 | 2026-11-14 / 2026-10-15 | MIT | 117 / 26 | PDF imperativo + tablas. | Válido, pero de más bajo nivel. |
| Hopding/pdf-lib | 8699 | 2024-07-17 | MIT | 320 | Modificar PDFs existentes. | **No** (parado y otro uso). |
| resend/react-email + resend-node | 20010 / 986 | 2026-11-26 | MIT | 32 / 20 | Email al taller y al cliente con resumen y PDF. | **Sí** (o nodemailer por SMTP del dominio). |
| nodemailer/nodemailer | 17719 | 2026-11-26 | MIT-0 (la API dice NOASSERTION) | 1 | Envío SMTP. | **Sí** si no se quiere SaaS de email. |
| altcha-org/altcha | 2922 | 2026-11-20 | MIT | 1 | Anti-spam autoalojado por proof-of-work, compatible con RGPD y sin cookies. | **Sí** en el formulario de pedido y contacto. |
| transloadit/uppy / pqina/filepond | 31093 / 16392 | 2026-11-26 | MIT | 173 / 149 | Subir planos o fotos adjuntas al pedido. | **Opcional.** Con un `<input type=file>` y subida a R2/S3 suele bastar. |
| drizzle-team/drizzle-orm / kysely-org/kysely | 36399 / 14382 | 2026-11-25 / 2026-11-24 | Apache-2.0 / MIT | 2085 / 224 | Acceso tipado a SQLite (D1) o Postgres para los pedidos. | **Sí** (uno de los dos). |
| tursodatabase/libsql | 17386 | 2026-11-20 | MIT | 501 | SQLite en servidor o edge. | Alternativa a D1. |

---

## 7. UI y movimiento

| Repo | ★ | Último push | Licencia | Issues | Uso aquí | Veredicto |
|---|---|---|---|---|---|---|
| tailwindlabs/tailwindcss | 98850 | 2026-11-25 | MIT | 115 | Estilos. | **Sí.** |
| shadcn-ui/ui | 129170 | 2026-11-26 | MIT | 1756 | Componentes que se copian al repo (tabla, diálogo, select, tabs, toast). No es una dependencia que se actualice sola: el código pasa a ser tuyo. | **Sí** para la isla React. |
| radix-ui/primitives | 19597 | 2026-10-14 | MIT | 307 | Base accesible de shadcn. | **Sí** (viene incluida). |
| mui/base-ui | 11500 | 2026-11-26 | MIT | 502 | Primitivas sin estilos; shadcn también la admite como base. | Alternativa a Radix. |
| huntabyte/bits-ui | 3682 | 2026-11-25 | MIT | 36 | Primitivas para Svelte. | Solo con SvelteKit. |
| chakra-ui/ark | 5488 | 2026-11-26 | MIT | 2 | Primitivas multi-framework. | No hace falta. |
| saadeghi/daisyui | 43016 | 2026-11-26 | MIT | 66 | Clases de componentes sobre Tailwind, sin JS. | **Opcional** para las páginas de contenido (Astro sin React). |
| lucide-icons/lucide | 26019 | 2026-11-26 | ISC (la API dice NOASSERTION) | 284 | Iconos. | **Sí.** |
| motiondivision/motion | 35595 | 2026-11-26 | MIT | 8 | Microtransiciones de la UI (panel de precio, añadir pieza). | **Sí, con mesura.** Solo en la isla. |
| greensock/GSAP | 31315 | 2026-11-04 | **Licencia propia de Webflow "no charge"**, no OSI. Permite uso comercial y prohíbe hacer herramientas visuales que compitan con Webflow. | 6 | Animaciones de scroll de alto nivel. | **No hace falta.** Una web de almacén no necesita scrollytelling. La licencia es gratuita pero propietaria y revocable. |
| darkroomengineering/lenis | 17498 | 2026-11-26 | MIT | 26 | Scroll suave. | **No.** Empeora la usabilidad en una herramienta con tablas y formularios y no aporta nada a un cliente profesional. |
| pmndrs/react-spring | 29350 | 2026-11-26 | MIT | 73 | Animación con física. | **No.** Duplicaría Motion. |
| emilkowalski/sonner | 13303 | 2026-08-10 | MIT | 89 | Toasts. | Viene con shadcn. |

---

## Arquitectura común (sirve para los tres stacks)

```
Lista de piezas (manual / CSV / Excel / CSV de OpenCutList / configurador 3D fase 2)
   └─ Zod: validar (medidas ≤ tablero − saneado, veta, cantos por lado, cantidades)
        └─ packingsolver WASM en Web Worker (rectangleguillotine)
             item.oriented = decorado.tieneVeta && !pieza.ignorarVeta
             cut_thickness = kerf de la sierra del taller (p. ej. 4 mm)
             trims = saneado del tablero
             bin_types = formatos del decorado (2850×2100, 2440×1220…) + retales si los hay
        └─ SVG del plan (React) + estadísticas (tableros, % aprovechamiento, ml de corte)
        └─ precio(pedido, tarifas): tableros o m² + ml de corte + ml de canto por tipo + mecanizados
             (la misma función TS se ejecuta en cliente y en servidor; el servidor manda)
   └─ POST /api/pedido → BD (pedido + piezas en JSON) → email al taller con PDF y CSV
        → CSV en el formato que importe el software de la seccionadora del taller
```

Punto a confirmar con el taller: si su seccionadora ya tiene optimizador propio (Cut Rite, Ardis, OptiCut u otro), el plan de la web solo sirve para el **precio orientativo** y para que el cliente lo vea. Lo que hay que entregar al taller es un **CSV que su software importe**, no el plan de la web.

---

## Stacks recomendados

### Stack A: mínimo y casi gratis (recomendado para empezar)

- **Astro 6** (estático) + **isla React** para el configurador de corte.
- **packingsolver** compilado a WASM en CI y servido solo en `/presupuesto`, con las cabeceras COOP/COEP en esa ruta.
- **Keystatic** (o Sveltia CMS) para decorados, cantos, tarifas y trabajos realizados, todo en git. Imágenes de muestras con `astro:assets` o en Cloudflare R2.
- **Zod**, **PapaParse**, **read-excel-file**, **zustand**, **Tailwind + shadcn/ui**, **Motion** (poco), **Lucide**.
- Pedidos: **endpoint de Astro en Cloudflare Workers** + **D1** (SQLite) con Drizzle + email con **Resend** o SMTP + **Altcha**. PDF con **pdfme** o **react-pdf**.
- **Pagefind** para el catálogo y **Umami** o Cloudflare Web Analytics.
- Hosting: Cloudflare Pages/Workers, 0 € en el tier gratuito para este volumen. Dominio aparte.
- **Por qué:** casi no hay servidor que mantener, el contenido se edita en un panel, el sitio de contenido carga rápido (SEO local) y el único componente complejo (el optimizador) es una librería MIT con mantenimiento activo. **Lo que no trae:** un backoffice de pedidos con estados. El taller recibe emails y, si hace falta, una página `/admin/pedidos` protegida y sencilla.

### Stack B: con backoffice de pedidos y catálogo en BD

- **Next.js + Payload 3** con Postgres o SQLite. Colecciones `decorados`, `cantos`, `tarifas`, `trabajos` y `pedidos` (estados: recibido, revisado, en corte, listo, entregado), más usuarios para los carpinteros habituales (tarifa profesional).
- Configurador: el mismo de A (isla React, packingsolver WASM). R3F + drei en la fase 2.
- Pago opcional con **Stripe Checkout** usando `price_data` dinámico una vez el taller confirma.
- Hosting: VPS de 5-10 €/mes (Docker; Coolify si se quiere panel, Apache-2.0) **o** Vercel Pro (~20 $/mes, porque Hobby no admite uso comercial).
- **Por qué:** un solo admin para contenido y pedidos, con cuentas de cliente y tarifas por cliente. **Coste:** hay un servidor y una BD que mantener y Payload es grande (1.757 issues abiertas). Una variante más ligera es **Astro + PocketBase** en el mismo VPS (un binario, admin incluido), con la contrapartida de que es pre-1.0.

### Stack C: tienda completa (solo si se venden también productos de catálogo)

- **Medusa v2** (core MIT) + storefront en Astro o Next. Workflow propio que envuelve `addToCartWorkflow` con `unit_price` calculado en servidor a partir de las piezas, y las piezas en `metadata` de la línea (o en un módulo propio enlazado).
- CMS: Payload o Keystatic para el contenido editorial.
- Infraestructura: Node + Postgres + Redis, unos 15-30 €/mes.
- **Por qué:** carrito mixto (corte a medida + herrajes + tableros enteros), stock, cuentas, pagos y devoluciones ya resueltos. **Por qué no al principio:** el corte a medida no es catálogo, y se paga en complejidad por funciones que hoy no hacen falta. Vendure resuelve mejor el "producto configurable" (`OrderItemPriceCalculationStrategy`), pero es GPL-3.0 y más pesado.

### Descartes transversales

- GPL/AGPL en código que va al navegador: OpenCutList, opcut, autocut, deepnest-next (TS), evershop.
- Librerías de sprites (potpack, maxrects-packer, bin-packing) como motor de corte de seccionadora, porque no generan guillotina.
- SaaS cerrados (Shopify, Sanity Content Lake), por coste recurrente y dependencia.
- GSAP y Lenis: no aportan a una herramienta de pedidos.
