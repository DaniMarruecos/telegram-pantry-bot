---
name: ciclo-megasl
description: Ejecuta una vuelta del bucle de mejora e investigación de la web de MEGA (megasl.com) sobre una capa (negocio, contenido, textos, UX, UI, front, back, SEO, rendimiento, seguridad o analítica). Úsala cuando Daniel pida mejorar, investigar o seguir iterando la web.
---

# Una vuelta del bucle de mejora (megasl.com)

Argumento opcional: la capa a trabajar. Sin argumento, elige la que marque `megasl/estado.md` o `megasl/plan.md`.

1. **Contexto.** Lee `megasl/CLAUDE.md`, `megasl/estado.md`, `megasl/proceso.md` y la última entrada de
   `megasl/bitacora.md`. Si existe `megasl/.agents/product-marketing.md`, léelo también.
2. **Investigar.** Busca lo vigente sobre la capa: fuentes primarias, competidores de `megasl/negocio.md`,
   foros y skills nuevas. Revisa `megasl/investigacion/pendiente.md` por si hay una pregunta abierta de esta capa.
   Cita enlace y fecha de cada fuente.
3. **Diagnosticar** con datos: capturas en móvil y escritorio, Lighthouse, lectura de textos, prueba del
   recorrido de un producto, según la capa (tabla de `megasl/proceso.md`).
4. **Proponer a Daniel** una mejora concreta: qué, por qué (negocio) y cómo se medirá. Espera su visto bueno.
5. **Construir** el cambio, pequeño y completo, con la skill adecuada de la tabla.
6. **Medir** igual que en el diagnóstico y comparar antes y después.
7. **Registrar:** entrada nueva arriba en `megasl/bitacora.md`; actualiza `megasl/estado.md`
   (siguiente acción) y `megasl/investigacion/pendiente.md` (nuevas preguntas y cerradas).
8. **Guardar:** commit en la rama de trabajo y push si hay acceso.

Habla con Daniel en positivo, claro y sin jerga. Una propuesta bien pensada cada vez.
