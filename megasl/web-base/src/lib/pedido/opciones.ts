// Opciones de cada formulario de presupuesto (estrategia/recorridos.md §2–§4, §7 y §8).
// Clave = valor que viaja en el pedido (sin tildes ni espacios). Texto = cómo se lee en el mensaje.
// El front usa estas mismas claves para los botones; la etiqueta visible del botón la escribe el redactor.
// Módulo sin dependencias de Node: se puede importar en el navegador.

export const PRODUCTOS = ['encimera', 'corte', 'cubrerradiador', 'general'] as const
export type Producto = (typeof PRODUCTOS)[number]

/** Prefijos de la referencia (recorridos.md §1.10). PUE y KIT quedan reservados para F2/F3. */
export const PREFIJO_REF = {
  corte: 'COR',
  encimera: 'ENC',
  cubrerradiador: 'CUB',
  puertas: 'PUE',
  general: 'CON',
  kit: 'KIT',
} as const

export const CANALES = ['whatsapp', 'web'] as const
export const PREFIERE = ['whatsapp', 'llamada', 'email'] as const
export const FRANJAS = ['manana', 'tarde'] as const

// --- Encimera (§2) ---
export const USOS = {
  cocina: 'cocina',
  bano: 'baño o lavabo',
  lavadora: 'lavadora y secadora',
  escritorio: 'escritorio o mesa',
  otro: 'otro',
} as const
export const MATERIALES_ENCIMERA = {
  maciza: 'madera maciza',
  laminada: 'laminada',
  compacto: 'compacto',
  aconsejadme: 'que me aconsejéis',
} as const
export const ESPECIES = { roble: 'roble', haya: 'haya', abeto: 'abeto', otra: 'otra madera' } as const
/** Número de tramos de largo que pide cada forma (la isla añade uno). */
export const FORMAS = {
  recta: { texto: 'recta', tramos: 1 },
  L: { texto: 'en L', tramos: 2 },
  U: { texto: 'en U', tramos: 3 },
  isla: { texto: 'con isla', tramos: 2 },
} as const
export const HUECOS = {
  placa: 'placa',
  fregadero: 'fregadero',
  ninguno: 'ninguno',
  no_lo_se: 'no lo sé',
} as const
export const ENTREGAS_ENCIMERA = {
  recoger: 'la recojo en Mendívil 24',
  llevar: 'que me la llevéis',
  instalada: 'instalada',
  no_lo_se: 'aún no lo sé',
} as const

// --- Corte y canteado (§3) ---
export const ENTRADAS_CORTE = {
  archivo: 'despiece en archivo',
  piezas: 'piezas apuntadas en la web',
  idea: 'idea, sin despiece',
} as const
export const TABLEROS = {
  melamina: 'melamina',
  compacto: 'compacto',
  mdf: 'MDF',
  aglomerado: 'aglomerado',
  contrachapado: 'contrachapado',
  otro: 'otro tablero',
  en_archivo: 'viene en el archivo',
} as const
export const GROSORES_CORTE = {
  '10': '10 mm',
  '16': '16 mm',
  '19': '19 mm',
  otro: 'otro grosor',
  en_archivo: 'viene en el archivo',
} as const
export const CANTOS_CORTE = {
  sin: 'sin canto',
  pvc: 'PVC',
  abs: 'ABS',
  macizo: 'macizo',
  otro: 'otro canto',
  en_archivo: 'viene en el archivo',
} as const
export const MECANIZADOS = {
  bisagras: 'bisagras',
  canales: 'canales',
  ingletes: 'ingletes',
  formas: 'formas o curvas',
  otro: 'otro',
} as const
/** Canto de cada pieza. Lados según la plantilla L1/L2/A1/A2 (investigacion/competencia.md §5.2). */
export const CANTOS_PIEZA = {
  ninguno: { texto: 'sin canto', lados: [] as string[] },
  '1_largo': { texto: 'canto en 1 largo', lados: ['L1'] },
  '2_largos': { texto: 'canto en 2 largos', lados: ['L1', 'L2'] },
  todo: { texto: 'canto en todo', lados: ['L1', 'L2', 'A1', 'A2'] },
  otro: { texto: 'canto especial', lados: [] as string[] },
} as const
export const VETAS = { largo: 'L', ancho: 'A' } as const
export const ENTREGAS_CORTE = {
  recoger: 'lo recojo en Mendívil 24',
  llevar: 'que me lo llevéis',
} as const

// --- Cubrerradiador (§4) ---
export const MODELOS_CUBRE = {
  serena: 'Serena',
  veritas: 'Veritas',
  veritas_cajon: 'Veritas con cajón',
  caelum: 'Caelum',
  glass: 'Glass',
  gades: 'Gades',
  hispalis: 'Híspalis',
  toletum: 'Toletum',
  olas: 'Olas',
  mallorca: 'Mallorca',
  aconsejadme: 'que me aconsejéis',
} as const
export const ACABADOS_CUBRE = {
  madera: 'madera',
  lacado_blanco: 'lacado blanco',
  lacado_blanco_roto: 'lacado blanco roto',
  aconsejadme: 'que me aconsejéis el acabado',
} as const
export const RODAPIE = { si: 'hay rodapié', no: 'no hay rodapié', no_lo_se: 'no sé si hay rodapié' } as const

/** Las claves de un objeto como tupla, para z.enum. */
export function claves<T extends Record<string, unknown>>(o: T): [keyof T & string, ...(keyof T & string)[]] {
  return Object.keys(o) as [keyof T & string, ...(keyof T & string)[]]
}
