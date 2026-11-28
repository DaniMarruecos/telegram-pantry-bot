# La oficina — cómo se hace la web de MEGA

Claude principal es el **jefe de proyecto**: reparte el trabajo, revisa cada entrega y decide si pasa.
Los trabajadores son subagentes. Cada uno lee `oficina/normas.md` y su ficha de `oficina/roles/`.
Daniel es el cliente interno: valida la dirección y la entrega final.

## Organigrama
| Puesto | Ficha | Entrega |
|---|---|---|
| Analista de negocio | `roles/analista-negocio.md` | `.agents/product-marketing.md`, `investigacion/clientes.md` |
| Investigador de búsquedas y competencia | `roles/investigador-busquedas.md` | `investigacion/busquedas.md` |
| Investigador de diseño | `roles/investigador-diseno.md` | `investigacion/referencias-diseno.md`, skills de diseño instaladas |
| Arquitecto de la web | `roles/arquitecto.md` | `estrategia/mapa-web.md`, `estrategia/recorridos.md` |
| Redactor | `roles/redactor.md` | `contenido/voz.md`, `contenido/textos/*.md` |
| Director de arte (sigue `proceso-diseno.md`) | `roles/director-arte.md` | `diseno/direccion.md`, `diseno/tokens.css` |
| Desarrollador front | `roles/dev-front.md` | páginas en `web-base/` |
| Desarrollador back | `roles/dev-back.md` | presupuestos, emails, antispam, panel de edición en `web-base/` |
| Control de calidad | `roles/calidad.md` | `calidad/informe-AAAA-MM-DD.md` |

## Rondas (siguen `plan.md`)
1. **Entender el negocio** — analista, investigador de búsquedas e investigador de diseño, en paralelo.
2. **Decidir la web** — arquitecto; después redactor y director de arte, en paralelo.
3. **Construir** — dev front y dev back, en paralelo, cada uno en su parte del código.
4. **Revisar** — control de calidad en frío; los arreglos vuelven al puesto que toque; se repite hasta pasar.

## Puerta de calidad del jefe (entre ronda y ronda)
- Cada afirmación del negocio sale de `negocio.md` o de una fuente citada.
- Cada producto tiene su camino hasta pedir presupuesto.
- Los textos suenan a persona del taller, en positivo y sin vocabulario de IA.
- Las decisiones de diseño se apoyan en referencias reales y en el negocio.
- **Diseño:** pasa solo con una crítica en frío (otro agente, rúbrica de Impeccable y huellas de IA de Taste)
  con nota mínima, comparada lado a lado con las webs que Daniel pone como listón. El jefe mira el resultado,
  no la justificación. Nada visual llega a Daniel por debajo de ese listón.
- Lo que falla vuelve al trabajador con el motivo concreto.

## Registro
El jefe anota cada ronda en `bitacora.md` y el punto actual en `estado.md`.
