# Encargo «el salto» — primera pantalla de la portada de MEGA (28-11-2026)

## Lo que pide Daniel (literal)
- "Todo lo que has hecho no me gusta: cosas muy típicas con IA, como una frase y cambiar los colores en la mitad
  de la frase. El típico contenido. Tienes que dar un salto: esto me valdría hace un año, ahora no."
- "No quiero algo complicado: es una web sencilla pero muy atractiva. Que todo esté muy cargado o herramientas
  complicadas muchas veces no es mejor."
Lee también `megasl/diseno/gusto-daniel.md` entero.

## El negocio en tres líneas
Maderas Eugenio García (MEGA). Almacén de tablero y taller de carpintería en la calle Mendívil 24, Puente de
Vallecas, Madrid, desde 1989. Venden tablero (melamina, MDF, compacto…), lo cortan y cantean a medida, y hacen
encimeras, puertas y cubrerradiadores. Teléfono 915 510 262. Datos: `megasl/negocio.md` (solo verificados).

## Qué entregas
La **primera pantalla** de la portada (y, si la idea lo pide, el arranque de la segunda), en HTML estático en tu
carpeta `/tmp/claude-0/-home-user-telegram-pantry-bot/4cb1a656-fbcb-52c7-b8ab-a23c9aae1301/scratchpad/oficina/salto/<tu-letra>/`:
`index.html` + `img/` + `fonts/`. Capturas a 1440×900 y 390×844 (deviceScaleFactor 2 para que se vean nítidas):
`captura-1440.png`, `captura-390.png`. Un `nota.md` de 10 líneas: la idea, la letra (nombre, fundición,
licencia), el color y de dónde sale, las fotos (origen y licencia) y el único momento de movimiento.

## Reglas duras
1. Sencilla: una idea, pocos elementos, mucho aire. Nada que necesite explicación.
2. Cero huellas de IA: ni palabras de otro color dentro de un titular, ni subrayados de rotulador, ni etiquetas
   en mayúsculas sobre el titular, ni tarjetas con sombra, ni rejillas de 3, ni pasos 1-2-3, ni "quiénes somos",
   ni degradados, ni crema + serif + terracota, ni negro + verde ácido, ni emojis.
3. Letra con carácter y poco vista. Prohibidas: Inter, Roboto, Open Sans, Lato, Montserrat, Poppins, Raleway,
   Nunito, DM Sans, Manrope, Space Grotesk, Plus Jakarta Sans, Outfit, Sora, Figtree, Instrument Sans/Serif,
   Playfair, Cormorant, Lora, Merriweather, Fraunces, EB Garamond, Source Serif, Work Sans, Libre Franklin,
   Literata, Hepta Slab, Atkinson Hyperlegible, Archivo. Candidatas investigadas (láminas y licencias en
   `scratchpad/oficina/moodboard/D/` y `megasl/investigacion/identidad-con-raiz.md`): Canarina, Valley Sans,
   Redaction, Compagnon, Isometra, Plein, Avara, Scoutie, Coconat, Absans, Alan Sans, Azabache, MTM (de pago).
   Autoaloja la fuente.
4. Texto: poco y concreto, con datos reales de `negocio.md`. Un titular que diga algo cierto que solo puede decir
   MEGA. Nada de folleto. Usa la skill `copy-taste` (`megasl/.claude/skills/copy-taste/`).
5. Fotos grandes y buenas. Las de MEGA son pocas y malas: usa fotos de ejemplo con licencia (Unsplash o
   Wikimedia) buscadas con `node megasl/.claude/skills/design-taste-frontend/scripts/photos.mjs search "<tema>"`
   (o la API pública de Unsplash/Commons si no va): tablero apilado visto de canto, cantos de colores, almacén de
   madera, seccionadora, manos midiendo, virutas… Nada de stock de oficina ni de gente posando. Créditos en
   `nota.md`.
6. Movimiento: uno, fino y con sentido (entrada del titular o de la foto). Respeta `prefers-reduced-motion`.
7. Teléfono y dirección reales, visibles sin buscar.
8. Prueba de la fontanería: si cambias MEGA por una fontanería y la pantalla sigue valiendo, no vale.
9. Mira tú tus capturas antes de entregar, crítica con `megasl/.claude/skills/impeccable/reference/critique-rubric.md`
   y `craft-floor.md`, corrige, y como máximo 3 vueltas. Entrega solo si tú mismo la pondrías al lado de
   Huguet, Lajoya, Union Boulangerie o Labour and Wait (capturas en `scratchpad/oficina/moodboard/A` y `B`).

No hagas commits. Informe final de 8 líneas con las rutas.
