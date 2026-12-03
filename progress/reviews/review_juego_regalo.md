# Review — juego-regalo "Salvar la película" (2026-12-03)

**Veredicto: APROBADO** (subagente `reviewer`, en frío sobre `git diff --staged`).

Alcance: `regalo/index.html`, `regalo/smoke.test.js`, `progress/*`. No toca el bot.
Invariantes del bot: N/A u OK. Test de humo ejecutado por el reviewer: verde. Sin secretos.
Verificado a mano: solución única en los dos casos de deducción, 5 diferencias sin solapes,
8 preguntas en el quiz, ritmo sin game over, progreso guardado coherente.

Hallazgos (ninguno bloqueante) y qué se hizo:

1. Media — el final no tenía salida si no se acertaba la ciudad. **Arreglado**: tras la 3.ª
   pista aparece "Enséñame la respuesta"; además se aceptan más variantes (Gran Manzana,
   Manhattan, "Nueva York, EEUU"…).
2. Baja — pedir pista borraba lo escrito. **Arreglado**.
3. Baja — progreso de localStorage sin validar. **Arreglado** (se valida la forma).
4. Baja — valores de `CONFIG` sin escapar en `innerHTML`. No arreglado: los escribe el autor,
   no hay entrada de usuario. Ojo con `<` en nombre/firma y con preguntas personales sin `mal`.
5. Baja — Safari iOS: `dvh`/`aspect-ratio` piden iOS ≥ 15.4; `AudioContext` sin `resume()`
   (el sonido puede quedar mudo tras una interrupción). No arreglado.
6. Baja — el test no cubría la persistencia. **Arreglado** (recarga, guardado corrupto).

Los arreglos 1-3 y 6 se aplicaron después del dictamen; el test de humo ampliado pasa.

**Cambios posteriores sin re-revisar (misma sesión):** reescritura de textos, canvas a todo el
ancho con modo `compact`, sprite de la protagonista y pruebas de maquetación en 5 tamaños de
móvil añadidas al test de humo (en verde). No cambia la lógica de las escenas.
Segunda tanda sin re-revisar: escena 1 pasa a ser un juego de parejas, protagonista de perfil
con entrada animada, música de fondo original. Test de humo actualizado y en verde.
Tercera tanda sin re-revisar: final sustituido por preestreno + mensajes de los hijos + sobre
real (se elimina adivinar la ciudad y la tarjeta de embarque). Test de humo actualizado y en verde.
Cuarta tanda sin re-revisar: preguntas personales 3 y 4; final rehecho en escenas animadas
(súplica, limusina, alfombra roja, cuenta atrás, móvil, "busca el último rollo"). Test en verde.
Quinta tanda sin re-revisar: final cambiado a la noche de los Óscar con apagón; imagen para el
marco digital (marco.html, hacer-marco.js, marco.png). Test en verde.
