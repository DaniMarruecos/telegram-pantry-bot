// Datos del negocio. Todo sale de megasl.com, Yelp o Empresite (noviembre de 2026).
// Lo marcado como "confirmar" hay que validarlo con MEGA antes de publicar nada.

export const negocio = {
  nombre: 'Maderas Eugenio García SL',
  marca: 'MEGA',
  desde: 1989,
  direccion: 'Calle Mendívil 24, 28038 Madrid',
  barrio: 'Puente de Vallecas',
  telefono: '915 510 262',
  telefonoE164: '+34915510262',
  email: 'megasl@megasl.com',
  whatsappWebColaboradora: '660 079 491', // confirmar: aparece en armariosmadrid.online y Páginas Amarillas
  cif: 'B79302261',
  mapa: 'https://www.google.com/maps/search/?api=1&query=Calle+Mendivil+24+28038+Madrid',
};

// Horario de Yelp (confirmar: Páginas Amarillas no da el viernes por la mañana). 0 = domingo.
export const horario: Record<number, [number, number][]> = {
  1: [[9, 13], [16, 19]], 2: [[9, 13], [16, 19]], 3: [[9, 13], [16, 19]], 4: [[9, 13], [16, 19]],
  5: [[9, 13], [16, 17]], 6: [], 0: [],
};

export type Decorado = { n: string; c: string; v: boolean };

// Colores muestreados de las fotos de su propia web.
export const melamina: Decorado[] = [
  { n: 'Blanco Soft', c: '#f3f5f2', v: false },
  { n: 'Gris Inglés Supermate', c: '#b9b9af', v: false },
  { n: 'Gris Azulado Soft', c: '#afb1a7', v: false },
  { n: 'Aluminio Soft', c: '#8d948f', v: false },
  { n: 'Gris GU Soft', c: '#444441', v: false },
  { n: 'Negro Soft', c: '#121215', v: false },
  { n: 'Textil Coral', c: '#cfc9c1', v: false },
  { n: 'Lino Habana', c: '#7c756b', v: true },
  { n: 'Albar Arena', c: '#c0b6a5', v: true },
  { n: 'Rojo Mallado', c: '#a83533', v: false },
];

export const compacto: Decorado[] = [
  { n: 'Bianco Ghiaccio', c: '#fdfefe', v: false },
  { n: 'Grigio Chiaro', c: '#bdbcaf', v: false },
  { n: 'Sabbia', c: '#dbcabc', v: false },
  { n: 'Grigio Grafite', c: '#39353d', v: false },
  { n: 'Nero', c: '#0b1118', v: false },
  { n: 'Verde Erbetta', c: '#84b75d', v: false },
  { n: 'Azzurro Polvere', c: '#aec2c3', v: false },
  { n: 'Azul Ducados', c: '#006aa9', v: false },
  { n: 'Blu Faenza', c: '#002758', v: false },
  { n: 'Giallo Piper', c: '#e9aa32', v: false },
  { n: 'Rosso', c: '#942a38', v: false },
];

// Formatos publicados en su web. "fmt: null" = formato a consultar.
export const tableros = [
  { name: 'Melamina 16 mm', fmt: [2440, 1220], dec: 'melamina', edge: true },
  { name: 'Melamina 19 mm', fmt: [2440, 1220], dec: 'melamina', edge: true },
  { name: 'Melamina 10 mm', fmt: [2440, 1220], dec: 'melamina', edge: true },
  { name: 'Compacto HPL 12 mm', fmt: [2100, 1860], dec: 'compacto', edge: false },
  { name: 'Otro tablero (MDF, aglomerado, rechapado...)', fmt: null, dec: null, edge: true },
];

export const cantos = ['PVC a juego', 'ABS', 'Acrílico', 'Chapa de madera', 'Madera maciza (hasta 15 mm)'];

// Saneado y grosor de sierra: valores habituales, a confirmar con el taller.
export const taller = { saneadoMm: 10, sierraMm: 4 };
