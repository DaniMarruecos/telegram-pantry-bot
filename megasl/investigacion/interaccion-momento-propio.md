# El momento propio de MEGA: qué interacción puede ser lo memorable

Investigación de interacción, 28-11-2026. Pregunta: qué hacen hoy las mejores webs de producto físico a medida que
pueda convertirse en lo que la gente recuerde de la web de MEGA, con sentido para el negocio (traer pedidos de
presupuesto con medidas) y sin efecto vistoso vacío.

- Fichas de las 15 interacciones (qué hace, por qué funciona, cómo sería en MEGA, coste y riesgo):
  `scratchpad/oficina/moodboard/C/refs.json`.
- Capturas a 1440 y 390 px y 10 vídeos cortos (5-12 s, mp4) en la misma carpeta.
- Dos prototipos hechos para comprobar coste y viabilidad: `moodboard/C/prototipos/despiece.html` (usa el
  `guillotine-packer.js` de `web-base/public/js/`) y `moodboard/C/prototipos/tablero3d.html`.

## Resumen en tres líneas

1. **«Tu despiece»**: el formulario dibuja en vivo el plano de tu encimera o de tu corte y lo manda por WhatsApp
   como imagen. Es la candidata clara: útil para el taller, solo de MEGA y casi gratis con el motor que ya existe.
2. **«El muestrario de verdad»**: muestras escaneadas del mostrador, filtro por tono y el canto visto en 3D ligero.
3. **«Así se hace tu encimera»**: un deslizador que recorre fotos reales del taller. Cuenta el oficio; depende de las fotos.

---

## Candidata 1 · «Tu despiece»: el plano de tu pedido se dibuja mientras escribes y llega por WhatsApp

**Qué es.** En `/encimeras` y en `/corte`, cada medida que escribes se dibuja en el momento:

- **Encimera:** eliges la forma con pictogramas (recta, en L, en U, con isla; como en Reform), aparece la planta
  con la pared rayada y las cotas en rojo lápiz. Tocas una cota en el dibujo y la cambias ahí (TOP-SHELF). Añades
  el hueco del fregadero o de la placa y sale acotado desde el borde. Si el largo pasa del tablero, se marca la junta.
- **Corte:** las piezas se colocan sobre un tablero de 2440 × 1220 (o un compacto de 3050 × 1300) con el motor
  `guillotine-packer`. Piezas numeradas, retal rayado, «salen 2 tableros, aprovechas el 66 %». Tocas el borde de
  una pieza para cantearlo (Carpintería Samper).
- **Enviar:** «Enviar el plano por WhatsApp» convierte el dibujo en una imagen PNG y la comparte con el texto del
  pedido.

**Por qué es el momento propio (negocio, no efecto).**

- **El taller recibe el pedido ya entendido.** Hoy llega «una encimera de 2,60 en L»; con esto llega un plano
  acotado con huecos y cantos. Menos llamadas de ida y vuelta para dos personas que atienden mostrador y taller.
- **Corta errores antes de que cuesten un tablero.** El dibujo delata el «72 en vez de 720» mejor que un aviso de
  texto: la pieza sale ridícula en pantalla.
- **Es el producto, no una metáfora.** El despiece es lo que imprime la seccionadora; el carpintero lo reconoce y
  el vecino lo entiende porque son rectángulos con medidas. Desarrolla la cota roja, que es lo mejor del boceto
  actual (`calidad/critica-diseno-2026-11-28.md` §4.2).
- **Entra por el canal que ya usan.** WhatsApp es el canal principal de la demo; la imagen en el chat es el
  presupuesto pedido, sin cuentas ni carritos.
- **El listón cercano existe, y está en otro sitio.** En Madrid, Tableros Huertas (Colmenar Viejo) ya genera un PDF
  del despiece con su aprovechamiento dentro de una tienda con carrito, y Leroy Merlin tiene su configurador de corte
  (`competencia.md`); fuera, Carpintería Samper (Murcia) marca cantos tocando el borde. Lo que no se ha visto en
  ninguno es el plano de encimera y de corte dibujado en vivo y enviado como imagen por WhatsApp a un taller que
  contesta. MEGA no compite en carrito: compite en que el pedido llegue claro a dos personas que lo resuelven
  [confirmar con una revisión de Tableros Huertas antes de presentarlo como diferencia].

**Coste (medido).**

| Pieza | Peso | Servidor |
|---|---|---|
| `guillotine-packer.js` (ya está en `web-base/public/js/`) | 20 KB, 7,5 KB gzip | No |
| Dibujo SVG + envío (prototipo `despiece.html`) | 7 KB, 3,2 KB gzip | No |
| Planta de encimera con huecos y edición de cotas sobre el dibujo | ≈8-15 KB estimado | No |

Funciona como isla de Astro, sin backend. `formularios.ts` ya llama a `GP.packer` pero solo para contar tableros;
falta dibujar el resultado y exportarlo. Estimación de trabajo: 3-5 días de front para encimera y corte, con
pruebas en móvil.

**Lo que hay que saber antes de prometerlo.**

- **WhatsApp no acepta una imagen desde un enlace `wa.me`.** La imagen solo viaja como adjunto con la API Web Share
  con archivos: funciona en Chrome Android, Safari iOS y Chrome de Windows. En Firefox de escritorio y en Linux no
  (en la prueba con Chromium en Linux, `canShare` dio falso). Respaldo del prototipo: descarga el PNG y abre
  WhatsApp con el texto ya escrito para adjuntarlo a mano. La alternativa sin fricción necesita servidor (subir la
  imagen y mandar un enlace): decisión del dev back. Como el cliente típico usa el móvil, el camino principal funciona.
- **El despiece es orientativo.** La seccionadora y el taller deciden el corte real. Texto fijo: «plano orientativo;
  el taller lo revisa y te confirma».
- **Si hay veta, no se gira la pieza.** El motor ya lo contempla (`allowRotation: false`).
- **El móvil primero.** TOP-SHELF esconde el plano en 390 px (ver captura); el nuestro tiene que poner el dibujo
  encima de los campos o en una pestaña fija.
- **Riesgo de frialdad.** Si se dibuja como software (líneas grises, letra de máquina) parece optiCutter. Antídoto
  de la crítica: veta escaneada real, cota roja de lápiz, tipografía de rótulo. El prototipo usa una veta de mentira;
  con los escaneos de muestras cambia por completo.
- **Movimiento.** Las piezas deben asentarse con un ease-out de ≈400 ms al cambiar una medida, y dibujarse sin
  animación con «reducir movimiento». El prototipo aún redibuja sin animar (falta reutilizar cada pieza por su número).

## Candidata 2 · «El muestrario de verdad»: el material se ve como en el mostrador

**Qué es.** Las 10-12 muestras de melamina y compacto escaneadas con luz de día se convierten en el selector de
material: chips de tono (claro, medio, oscuro, gris; como holzplatte24), tocar una muestra la abre a tamaño real
para ver la veta y, en la ficha de canteado, un tablero que gira con el dedo enseña cómo queda con canto blanco,
negro o madera (prototipo `tablero3d.html`). Para los decorados Egger, un enlace «Pruébalo en una cocina» al
Virtual Design Studio, que Egger deja enlazar.

**Por qué para el negocio.** El material es la duda que más frena (qué color, qué canto) y se resuelve hoy en el
mostrador. Ver la muestra real y el canto acerca esa decisión y empuja a la visita al almacén («ven a verla»). Es
contenido que solo MEGA tiene: sus muestras.

**Coste.** Tablero 3D en CSS: 3,2 KB (1,5 KB gzip), sin librerías. Para comparar (medido): three.js r170 pesa 171 KB
gzip y model-viewer 4.0, 257 KB gzip; no hacen falta para una caja. Escaneos: ≈60-150 KB por muestra en AVIF.
El VDS de Egger: 0 KB, es un enlace. Sin servidor.

**Riesgo.** El color en pantalla nunca es exacto: siempre al lado «el tono real, en la muestra del almacén». El 3D
resta seriedad si parece un render; con textura real y luz plana funciona. Depende de escanear las muestras, que
es fácil (planas, móvil y luz de día) y ya está pedido en la crítica de diseño. La lente de vidrio de
glass.samasante.com sería una lupa más espectacular, pero es una versión 0.1, pesa 104 KB y no aporta más que un
zoom normal.

## Candidata 3 · «Así se hace tu encimera»: el taller paso a paso, al ritmo del cliente

**Qué es.** Un deslizador bajo una tira de 6-8 fotos reales: el tablero en la seccionadora, el corte, el canteado,
el hueco del fregadero, la pieza envuelta para entrega. Arrastras y avanzas el proceso, con un rótulo de paso
(la idea del deslizador de montaje de LEGO, vista en 60fps.design).

**Por qué para el negocio.** Daniel pidió «oficio y gente detrás». Esto lo cuenta con hechos y quita el miedo del
particular a encargar algo a medida («¿y luego qué pasa?»). Sirve en encimeras, cubrerradiadores y puertas.

**Coste.** Un `input range` y unas imágenes: ≈1 KB de JS; el peso son las fotos. Sin servidor.

**Riesgo.** Sin la sesión de fotos (prioridad 1 del dossier) no existe; con fotos malas resta. Por eso va tercera.

---

## Lo que se queda fuera y por qué

- **Efectos de las galerías de Daniel.** scrolltide.co y motionsites.ai son bibliotecas de pago de prompts y
  plantillas para generar webs con IA (efectos de scroll cinematográficos, tarjetas que arden). 3dicons.co son iconos
  3D genéricos. Son el aspecto de «web hecha por IA» que Daniel quiere evitar. De ahí se rescatan dos técnicas con
  sentido: las tarjetas que se apilan al hacer scroll, hechas con CSS nativo y sin JavaScript (para «cómo pedir en
  3 pasos», ficha `css-scroll-pasos`), y de 60fps.design la rueda que se arrastra para ajustar un número (una regla en
  milímetros en el móvil) y el deslizador de montaje (candidata 3).
- **Configuradores 3D completos** (Tylko, planificador de IKEA): mucho peso y meses de trabajo para un almacén que no
  vende online. El 3D, como detalle, se resuelve con CSS.
- **Precio cerrado en pantalla** (Samper, holzplatte24, TOP-SHELF): MEGA no publica precios sin validar (norma 2).
  Se puede enseñar «ejemplos de precio» con fecha, como Superfront, si el negocio da las cifras.

## No se pudo capturar

Tylko, Worktop Express (Cloudflare), Hornbach (captcha), Leroy Merlin (acceso restringido a navegadores
automáticos), tischlersache.at (Cloudflare) y Awwwards (error 502). No se insistió en saltar las protecciones.
Encimeria, Maderas Pérez, Matter/Hem, Formica y Kronospan no se capturaron por tiempo; Kronospan tiene un escáner
de decorado, pero solo dentro de su app (fuente: kronospan.com/en_EN/kronodesign-app).

## Fuentes

Configuradores visitados el 28-11-2026: top-shelf.de/en/products/worktop-configurator,
configuratumadera.es/corte, ilicut.com/es_ES/configurateur/encimera-de-cocina, opticutter.com/cut-list-optimizer,
holzplatte24.com (configurador), outline.reformcph.com, plykea.com/quote,
superfront.com/en_eu/kitchens/guide/price-examples, vds-egger.com, 60fps.design, glass.samasante.com,
scroll-driven-animations.style. Pesos de three.js, model-viewer y liquid-glass medidos descargando de cdn.jsdelivr.net
el mismo día.
