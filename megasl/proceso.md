# Bucle de mejora e investigación continua

Cada vuelta del bucle trabaja **una capa** y termina con algo medible y escrito.
Se lanza con la skill `/ciclo-megasl`. Lo aprendido va a `bitacora.md`; lo pendiente, a `investigacion/pendiente.md`.

## Las 6 fases de cada vuelta
1. **Investigar.** Qué se sabe hoy de esta capa: fuentes primarias, competidores, foros, skills nuevas.
   Cita cada fuente con su enlace y fecha.
2. **Diagnosticar.** Estado actual de la web en esa capa, con datos (capturas, Lighthouse, auditorías, lectura de textos).
3. **Proponer.** Una mejora concreta, con el porqué de negocio y el resultado esperado. Daniel la valida.
4. **Construir.** Cambio pequeño y completo, en `web-base/` o en los documentos de estrategia.
5. **Medir.** Las mismas pruebas del diagnóstico, antes y después. Sin medición, la vuelta queda abierta.
6. **Registrar.** Qué se hizo, qué cambió en los números, qué se aprendió y qué toca después.

## Las capas y su criterio de calidad
| Capa | Qué cubre | Cómo se mide | Herramientas |
|---|---|---|---|
| **Negocio y estrategia** | Qué vende cada web, a quién, qué línea priorizar | Documento de contexto validado por Daniel y por el negocio | `product-marketing`, `competitors`, `customer-research` |
| **Estrategia de contenido** | Qué páginas existen y por qué, qué pregunta responde cada una, búsquedas que cubre | Cada producto con página, intención de búsqueda y llamada a la acción | `site-architecture`, `seo-audit`, plugin Website Copywriting |
| **Textos** | Voz de MEGA, claridad, datos reales, sin rastro de IA | Revisión con `copy-editing` y lectura en voz alta; cero afirmaciones sin respaldo | `copywriting`, `copy-editing`, Taste `copy-taste` |
| **UX** | Recorrido de cada producto hasta pedir presupuesto, formularios, móvil | Tareas probadas en móvil: encontrar encimera y pedir presupuesto en menos de 1 minuto | `cro`, Design `design-critique`, UI/UX Behaves |
| **UI y diseño visual** | Tipografía, color, composición, fotos, identidad | Crítica de diseño con capturas; validación de Daniel | frontend-design, Impeccable, Taste, Emil Kowalski, Vercel Guidelines, Jakub Krehel |
| **Front** | HTML semántico, CSS moderno, JS mínimo, accesibilidad | Lighthouse ≥ 95 en las cuatro notas; auditoría de accesibilidad sin fallos | Modern Web Guidance, Accessible Astro Starter |
| **Back** | Recepción de pedidos y presupuestos, panel para editar contenido, envío de emails, antispam, almacenamiento de fotos | Pedido de prueba de punta a punta; el negocio edita un texto sin ayuda | Astro (endpoints), Keystatic o Sveltia, Resend o SMTP, Altcha |
| **SEO técnico y local** | Datos estructurados, ficha de Google, páginas por servicio, velocidad | Validación de datos estructurados; páginas indexadas; posición en búsquedas locales | `seo-audit`, `schema`, localseoskills |
| **Rendimiento** | Peso, tiempos de carga, imágenes | LCP < 2 s en móvil; portada < 500 KB | Lighthouse, Modern Web Guidance `performance` |
| **Seguridad y legal** | Cabeceras de seguridad, formularios, RGPD, cookies, aviso legal | Revisión de cabeceras; textos legales completos; consentimiento correcto | Modern Web Guidance `security` |
| **Analítica** | Saber qué pasa: visitas, búsquedas, presupuestos pedidos | Eventos de presupuesto registrados; informe mensual | Umami o Cloudflare Web Analytics |

## Ritmo
- **Cada sesión de trabajo:** una o dos vueltas del bucle sobre la capa que toque según `plan.md`.
- **Investigación de fondo (semanal):** skills y plugins nuevos, cambios de Google, competidores de Madrid.
  Se añade a `investigacion/pendiente.md` y se decide en la siguiente sesión qué entra.
- **Revisión completa (al cerrar cada paso del plan):** todas las capas medidas de nuevo y comparadas.
