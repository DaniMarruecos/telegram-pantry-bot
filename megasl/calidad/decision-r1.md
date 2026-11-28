# Decisión del jefe · ronda 1 del panel (portada A2, 28-11-2026)

Notas: Impeccable 28/40 y listón 6/10 · Taste: 15 huellas, molde repetido · Detalle: bloqueo por la cabecera a 320 px.
Fuentes: `panel-r1-impeccable.md`, `panel-r1-taste.md`, `panel-r1-detalle.md`.

## Entra (el diseñador lo hace en la ronda 2)
**Composición**
1. Romper el molde de dos mitades: solo la entrada va partida. «La gente»: la foto manda (12 columnas en 3:2 o 1-7) con
   la reseña al lado o debajo. «Profesionales»: franja de lectura sin columna derecha. (Impeccable + Taste)
2. «Lo montas tú» y «Te lo hacemos» bajan al tamaño de lectura (M); el nombre queda como único titular grande de la
   primera pantalla. Siguen siendo 3 tamaños. (Impeccable + Taste)
3. Foto del canto más grande en la primera pantalla (~55 % del alto: `clamp(360px, calc(100svh - 440px), 560px)`),
   sin la raya turquesa; en móvil 4:3 y que asome la estantería. (Impeccable + Detalle)
4. Baldas que se lean como enlaces: flecha en la columna 12 (chevron en móvil) que se mueve al pasar. (Impeccable)
5. Un solo botón negro por pantalla; WhatsApp como enlace. (Impeccable)
6. Juntar los dos grupos de la estantería (96 → 48 px). (Impeccable)

**Fotos** (de ejemplo, con licencia y crédito)
7. Canto: pila de tablero, melamina o MDF de canto, limpia; si no hay mejor, recorte limpio de la actual.
8. La gente: foto de taller con alguien trabajando (seccionadora, canteadora) con luz natural; fuera el macro con flash.

**Texto** (respetando la jerarquía)
9. «Quien te atiende en el mostrador es quien después corta tu tablero» sale como titular: no está confirmado.
   El bloque se titula con algo cierto y neutro (p. ej. «La gente de Mendívil») en tamaño M.
10. La reseña va entera (habla de armarios) y con su origen claro: «Reseña en Google de nuestra ficha Armarios Madrid
    Online». El enlace a las reseñas dice adónde lleva.
11. IVA escrito igual en toda la estantería («IVA incluido» o «+ IVA» según el precio publicado, con la palabra
    completa). Sin datos repetidos (bisagras/canales/ingletes y «foto o boceto» una sola vez). Sin jerga para el
    particular: «cantos de formas» → «canteamos piezas con curvas»; «macizo» → «madera maciza».

**Detalle técnico** (todo P1 y P2 de `panel-r1-detalle.md`)
12. Cabecera móvil a 320 px sin solapes (`grid-template-columns: minmax(0,1fr) auto`, marca a dos líneas).
13. Imágenes con `srcset`/`sizes`, `loading="lazy"` fuera de la primera pantalla, `fetchpriority="high"` en el canto,
    canto móvil exportado a 1200 px.
14. Titular y texto alineados por la mayúscula; corregir `jerarquia.md`.
15. El velo de la foto se dispara cuando la imagen ha cargado.
16. Medida de línea máxima 60-75 caracteres.
17. «M-30» sin partir; enlaces del menú móvil de 44 px; Escape cierra el menú; sin resaltado pegado al tocar;
    interlíneas en múltiplos de 4 px.

## No entra (y por qué)
- Recuperar «un tablero entero no entra en casi ningún coche» en la portada: la jerarquía lo llevó a la página de
  corte y ahí se queda.
- Fundir el cierre con el pie: la jerarquía mantiene el cierre como bloque propio; puede cambiar de aspecto, no de lugar.
- La regla de cifras tabulares: inofensiva; se quita porque Wittgenstein ya las trae, sin más.
- Las reglas de Taste que chocan con el cliente (sin teléfono real, sin pies de foto): mandan las nuestras.

## Listón para pasar
Rúbrica de Impeccable ≥ 34/40, listón frente a Huguet/Nakagawa/Cumella/Union ≥ 8,5/10, Taste sin huellas, Detalle sin
bloqueos. Si no llega, ronda 3 con críticos nuevos.
