// Preguntas para el negocio, copiadas de megasl/negocio.md («Preguntas para el negocio», 1–21).
// Las usa /pendiente/ para la reunión. Si negocio.md cambia, actualiza esta lista.

export interface Pregunta {
  n: number
  texto: string
  /** Páginas de la demo donde se nota la respuesta. */
  paginas: string[]
}

export interface Grupo {
  titulo: string
  preguntas: Pregunta[]
}

export const grupos: Grupo[] = [
  {
    titulo: 'El negocio y las dos webs',
    preguntas: [
      { n: 1, texto: '¿Qué línea deja más margen y cuál les ocupa más tiempo: almacén y corte, o carpintería instalada?', paginas: ['/'] },
      { n: 2, texto: '¿Qué quieren que haga megasl.com: web del almacén y el taller, o una web única para todo?', paginas: ['/'] },
      { n: 3, texto: '¿Cómo les llegan hoy los presupuestos y cuántos se quedan sin cerrar?', paginas: ['/presupuesto/'] },
      { n: 4, texto: '¿Qué clientes quieren tener más: particulares, profesionales o instalaciones?', paginas: ['/'] },
      { n: 7, texto: '¿armariosmadrid.online es suyo y quién la lleva?', paginas: ['/', '/cubrerradiadores/'] },
      { n: 18, texto: '¿Qué proporción de clientes son profesionales y cuáles particulares? ¿Qué compran los profesionales y qué les hace volver? ¿Nos pasáis 5 clientes dispuestos a una llamada de 10 minutos?', paginas: ['/', '/corte-de-tableros/'] },
      { n: 21, texto: 'La ficha de Google se llama «Armarios Madrid Online». ¿Queréis una ficha a nombre de Maderas Eugenio García / MEGA para el almacén, o una sola con el nombre del negocio?', paginas: ['/contacto/'] },
    ],
  },
  {
    titulo: 'Horario, cita y WhatsApp',
    preguntas: [
      { n: 6, texto: 'Horario real, WhatsApp 660 079 491 y quién lo atiende.', paginas: ['/contacto/'] },
      { n: 9, texto: 'Google Maps dice que los lunes cerráis y vuestras webs dicen que abrís de lunes a jueves. ¿Cuál es el horario real? ¿La cita previa es para todo o solo para armarios? ¿Se puede ir a comprar tablero sin cita?', paginas: ['/contacto/', '/'] },
    ],
  },
  {
    titulo: 'Corte y canteado',
    preguntas: [
      { n: 10, texto: '¿Siguen vigentes los precios de la oferta de melamina (blanca 29,99 / 34,99 / 39,99 €; textil cactus 34,99 / 40,99 / 45,99 €; canteado PVC 1,95 €/m) y de las 23 puertas lacadas (182–291 € en block)?', paginas: ['/corte-de-tableros/', '/'] },
      { n: 11, texto: 'El corte gratis es «para cortes a escuadra y número limitado de piezas»: ¿cuántas piezas? ¿Qué cobráis a partir de ahí (corte, canteado por metro, mecanizado)? ¿Cortáis tablero que el cliente no ha comprado aquí?', paginas: ['/corte-de-tableros/'] },
      { n: 12, texto: '¿Qué plazo dais para un despiece cortado y canteado? ¿Etiquetáis las piezas? ¿Aceptáis el despiece en Excel, PDF o foto? ¿Lleváis el pedido a obra o a casa?', paginas: ['/corte-de-tableros/'] },
      { n: 20, texto: '¿Qué usos y clientes tiene el compacto HPL Abet (encimeras, baños, mobiliario exterior, profesionales)?', paginas: ['/encimeras/'] },
    ],
  },
  {
    titulo: 'Encimeras, armarios y cubrerradiadores',
    preguntas: [
      { n: 5, texto: '¿En qué materiales y modelos hacen encimeras?', paginas: ['/encimeras/'] },
      { n: 13, texto: '¿Vais a medir a casa antes de cerrar el precio del armario? (La portada dice «sin medición» y el blog «cerramos el presupuesto una vez medido».) ¿Cuánto tardáis en fabricar e instalar un armario?', paginas: ['/encimeras/'] },
      { n: 14, texto: '¿Dónde instaláis: solo Madrid capital (lo dice megasl.com para cubrerradiadores) o toda la Comunidad (lo dice armariosmadrid.online)?', paginas: ['/cubrerradiadores/', '/encimeras/'] },
    ],
  },
  {
    titulo: 'Personas, reseñas y fotos',
    preguntas: [
      { n: 8, texto: '¿Podemos hacer fotos del taller, la exposición y trabajos terminados?', paginas: ['/', '/encimeras/', '/contacto/'] },
      { n: 15, texto: '¿Quiénes son Santiago y Eugenio? Salen con nombre en las reseñas de Google. ¿Queréis salir con nombre y foto en la web?', paginas: ['/'] },
      { n: 16, texto: 'Los testimonios de vuestras webs (Juan M., Karina K., Cristina, Gabriel Pérez, Miguel Ángel Del Hoyo, Alejandro): ¿son reseñas de Google? ¿Podemos usarlos con nombre?', paginas: ['/', '/cubrerradiadores/'] },
      { n: 17, texto: '¿Podéis exportar las 54 reseñas de la ficha de Google, también las de 1–3 estrellas? Solo hemos podido leer 5.', paginas: ['/'] },
      { n: 19, texto: 'Las cifras «1.500+ proyectos» y «98 % clientes satisfechos» de armariosmadrid.online: ¿de dónde salen? Hasta que lo sepamos, no las usamos.', paginas: ['/'] },
    ],
  },
]

export const totalPreguntas = grupos.reduce((s, g) => s + g.preguntas.length, 0)
