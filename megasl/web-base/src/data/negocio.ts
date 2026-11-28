// Datos del negocio para el front. Fuente: megasl/negocio.md (megasl.com, armariosmadrid.online, Yelp,
// Páginas Amarillas y Empresite, noviembre de 2026). Lo que lleva `confirmado: false` o «confirmar» hay que
// validarlo con MEGA: en la demo se marca con <Confirmar> y sale en /pendiente/.
// Precios y reglas de medida editables por el negocio viven en las colecciones de src/content/ (las del back).

export const negocio = {
  nombre: 'Maderas Eugenio García',
  razonSocial: 'Maderas Eugenio García SL',
  marca: 'MEGA',
  cif: 'B79302261',
  desde: 1989,
  calle: 'Calle Mendívil 24',
  codigoPostal: '28038',
  ciudad: 'Madrid',
  barrio: 'Puente de Vallecas',
  direccion: 'Calle Mendívil 24, 28038 Madrid',
  telefono: '915 510 262',
  telefonoE164: '+34915510262',
  email: 'megasl@megasl.com',
  // Aparece en armariosmadrid.online y Páginas Amarillas. Sin confirmar (pregunta 6): en la demo los pedidos
  // van al número que Daniel pone en «Ajustes de la demo» (DemoExtras).
  whatsapp: '660 079 491',
  whatsappE164: '34660079491',
  whatsappConfirmado: false,
  plantilla: 2, // Empresite, 2023
  mapa: 'https://www.google.com/maps/search/?api=1&query=Calle+Mendivil+24+28038+Madrid',
  comoLlegar: {
    metro: 'Puente de Vallecas (línea 1), salida a la calle Peña Prieta',
    bus: 'El 141 para en la misma calle Mendívil',
    coche: 'Al lado de la M-30',
  },
  // Ficha de Google de Mendívil 24 (se llama «Armarios Madrid Online»). 4,3 con 54 reseñas, leído el 05-11-2026.
  google: {
    nota: '4,3',
    resenas: 54,
    fecha: '05-11-2026',
    enlace: 'https://www.google.com/maps/search/?api=1&query=Armarios+Madrid+Online+Calle+Mendivil+24+Madrid',
  },
  armarios: {
    web: 'https://www.armariosmadrid.online/',
    presupuesto:
      'https://www.armariosmadrid.online/presupuesto-armarios-a-medida-madrid/?utm_source=megasl.com&utm_medium=referral',
  },
  // En la demo, «Puertas lacadas» lleva a la página actual de ofertas (mapa-web.md §5.1).
  puertasLacadas: 'https://www.megasl.com/ofertas/puertas-lacadas-en-blanco/',
  avisoLegal: 'https://www.megasl.com/aviso-legal/',
  sitio: 'https://www.megasl.com',
} as const

/** Enlace de WhatsApp general (sin texto). DemoExtras lo cambia por el número de la demo si está puesto. */
export const enlaceWhatsAppNegocio = `https://wa.me/${negocio.whatsappE164}`

// Horario: hay tres versiones publicadas y Google Maps dice que los lunes cierran (preguntas 6 y 9).
// Mientras no se confirme, la web dice «Llámanos antes de venir».
export const horario = {
  confirmado: false,
  textoProvisional: 'Llámanos antes de venir',
  ejemplo: 'De lunes a jueves, de 9 a 13 y de 16 a 19. Viernes, de 9 a 13.',
  versiones: [
    { fuente: 'Yelp', texto: 'Lunes a jueves, 9–13 y 16–19; viernes, 9–13 y 16–17' },
    { fuente: 'Páginas Amarillas', texto: 'Lunes a jueves, 9–13 y 16–19; viernes, 16–17' },
    { fuente: 'armariosmadrid.online', texto: 'Lunes a jueves, 9–13 y 16–19; viernes, 9–13; con cita previa' },
    { fuente: 'Google Maps', texto: 'Los lunes, cerrado' },
  ],
} as const

export type Decorado = { n: string; c: string; v: boolean }

// Decorados de melamina publicados en megasl.com (colores muestreados de sus fotos). v = lleva veta.
export const melamina: Decorado[] = [
  { n: 'Blanco Soft', c: '#f3f5f2', v: false },
  { n: 'Gris Inglés Supermate', c: '#b9b9af', v: false },
  { n: 'Gris Azulado Soft', c: '#afb1a7', v: false },
  { n: 'Aluminio Soft', c: '#8d948f', v: false },
  { n: 'Gris GU Soft', c: '#444441', v: false },
  { n: 'Negro Soft', c: '#121215', v: false },
  { n: 'Textil Cactus', c: '#d9d4c8', v: false },
  { n: 'Textil Coral', c: '#cfc9c1', v: false },
  { n: 'Textil Capuccino', c: '#a8998a', v: false },
  { n: 'Lino Habana', c: '#7c756b', v: true },
  { n: 'Albar Arena', c: '#c0b6a5', v: true },
  { n: 'Terra Arcade', c: '#b48a62', v: true },
  { n: 'Terra Vincen', c: '#9a7656', v: true },
  { n: 'Terra Yukon', c: '#c7a983', v: true },
  { n: 'Terra Etna', c: '#6d5747', v: true },
]

// Las 16 muestras de compacto Abet de su web (assets_raw/sw00–sw15). Nombres del boceto del director de arte.
export const compacto: { foto: string; n: string }[] = [
  { foto: 'sw09', n: 'Blanco' },
  { foto: 'sw08', n: 'Crema' },
  { foto: 'sw02', n: 'Beige' },
  { foto: 'sw12', n: 'Beige oscuro' },
  { foto: 'sw14', n: 'Gris grafito' },
  { foto: 'sw00', n: 'Negro' },
  { foto: 'sw04', n: 'Azul pastel' },
  { foto: 'sw15', n: 'Azul ducados' },
  { foto: 'sw13', n: 'Azul oscuro' },
  { foto: 'sw11', n: 'Verde pastel' },
  { foto: 'sw03', n: 'Verde claro' },
  { foto: 'sw10', n: 'Verde luminoso' },
  { foto: 'sw07', n: 'Amarillo' },
  { foto: 'sw06', n: 'Naranja' },
  { foto: 'sw01', n: 'Rojo' },
  { foto: 'sw05', n: 'Rojo inglés' },
]

// Tablero entero y taller: para contar tableros en el formulario de corte. Saneado y sierra, a confirmar.
export const tableroEntero = { largo: 2440, ancho: 1220 } as const
export const taller = { saneadoMm: 10, sierraMm: 4 } as const

export const cantos = ['PVC', 'ABS', 'acrílico', 'chapa', 'madera maciza'] as const
