# Proyecto megasl.com — reglas de trabajo

Proyecto aparte del bot de Telegram de este repositorio. Todo lo de MEGA vive en `megasl/`.
Las reglas del bot (`/CLAUDE.md` de la raíz) se aplican al código del bot; aquí mandan estas.

## Qué es
Rehacer la web de **Maderas Eugenio García (MEGA SL)**, almacén de carpintería y taller en
Calle Mendívil 24, 28038 Madrid (Puente de Vallecas), desde 1989. Daniel prepara la propuesta
para presentársela al negocio y la mantendrá después, con Claude.

## Cómo arrancar una sesión
1. Lee `estado.md` (dónde estamos y siguiente paso).
2. Lee `plan.md` (orden de trabajo y skill de cada paso) y `proceso.md` (el bucle de mejora).
3. Si el paso toca el negocio, lee `negocio.md`.
4. Lee la última entrada de `bitacora.md`.
5. Antes de construir, confirma el paso con Daniel.

Para iterar, usa la skill `/ciclo-megasl` (una vuelta del bucle sobre una capa).

## La oficina
Claude principal es el jefe de proyecto y reparte el trabajo entre subagentes con puesto fijo
(`oficina/README.md`, `oficina/normas.md`, `oficina/roles/`). El jefe revisa cada entrega en la puerta de
calidad antes de pasar de ronda, y hace los commits.

## Cómo trabajar con Daniel
- Habla claro, directo y en positivo. Frases cortas, sin jerga y sin palabrería de IA.
- Explica los términos técnicos la primera vez que salen.
- Primero el negocio y la estrategia, después el diseño, al final el código.
- Elige herramientas por evidencia: léelas por dentro, prueba lo que se pueda y cita la fuente.
- Propón una cosa bien pensada cada vez y espera su visto bueno antes de fabricar.
- Daniel decide la dirección visual y de tono. Él valida cada paso.

## Criterios de la web (de Daniel)
- Humana, cercana y seria. Que transmita oficio y gente detrás.
- Con personalidad propia: fuera el aspecto genérico de plantilla o de web hecha por IA.
- Sencilla cuando sencillo sea mejor.
- Completa en todas las capas: estrategia de contenido, textos, UX, UI, front, back, SEO, rendimiento,
  seguridad, legal y analítica (ver `proceso.md`).
- Pensada para lo que busca el cliente: cada producto con su camino hasta pedir presupuesto.

## Reglas de contenido
- Usa solo datos verificados del negocio (`negocio.md`). Lo dudoso va marcado como "confirmar".
- Testimonios, cifras y promesas: solo los que el negocio dé por buenos.
- Fotos reales del negocio cuando existan. En la demo, fotos de ejemplo con licencia (Unsplash/Wikimedia vía
  `photos.mjs` de Taste, con créditos), señaladas en modo demo como "aquí iría una foto vuestra de…" (decisión de
  Daniel, 28-11-2026).

## Decisiones tomadas
- Tecnología: **Astro**. Lo montan y mantienen Daniel y Claude. WordPress, descartado por Daniel.
- Base técnica medida: Accessible Astro Starter (ver `web-base/LEEME.md`).
- El diseño del primer intento quedó descartado por Daniel (1/10). Se rehace desde la estrategia.

## Dónde guardar
- Avances y decisiones: `estado.md`, mientras trabajas.
- Cada vuelta del bucle: entrada en `bitacora.md`.
- Preguntas de investigación abiertas: `investigacion/pendiente.md`.
- Documento de contexto del negocio de la skill `product-marketing`: `.agents/product-marketing.md`
  dentro de `megasl/`.
- Commits en la rama de trabajo de la sesión; nunca a `main` sin permiso.
