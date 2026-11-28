// Esquema del pedido de presupuesto (estrategia/recorridos.md §8) y reglas del mínimo de cada
// producto (§2, §3, §4 y §7). Lo usan el servidor (/api/presupuesto) y el front (plan B de la demo),
// así que no depende de Node. Zod llega con Astro (`astro/zod`): sin dependencia nueva.
import { z } from 'astro/zod'
import {
  ACABADOS_CUBRE,
  CANALES,
  CANTOS_CORTE,
  CANTOS_PIEZA,
  ENTRADAS_CORTE,
  ENTREGAS_CORTE,
  ENTREGAS_ENCIMERA,
  ESPECIES,
  FORMAS,
  FRANJAS,
  GROSORES_CORTE,
  HUECOS,
  MATERIALES_ENCIMERA,
  MECANIZADOS,
  MODELOS_CUBRE,
  PREFIERE,
  RODAPIE,
  TABLEROS,
  USOS,
  VETAS,
  claves,
} from './opciones'

// Mensajes de error en positivo y en el sitio (recorridos.md §1.8). Texto final: redactor.
export const ERRORES = {
  nombre: 'Dinos tu nombre para saber a quién contestamos',
  contacto: 'Déjanos un teléfono o un email para darte el precio',
  telefono: 'Revisa el teléfono: solo números, 9 cifras o más',
  telefonoLlamada: 'Déjanos un teléfono para llamarte',
  email: 'Revisa el email: le falta algo',
  codigoPostal: 'Pon tu código postal (5 cifras) para saber si llegamos',
  largo: 'Pon el largo o añade una foto y te lo calculamos',
  medidaRadiador: 'Pon las medidas del radiador o añade una foto',
  medida: 'Pon la medida en números, por ejemplo 62 o 62,5',
  opcion: 'Elige una de las opciones',
  archivo: 'Añade el archivo con tu despiece',
  pieza: 'Apunta al menos una pieza con sus medidas',
  tablero: 'Dinos de qué tablero son las piezas',
  idea: 'Cuéntanos qué quieres hacer o añade una foto o un boceto',
  consulta: 'Cuéntanos qué necesitas o añade una foto',
  largoTexto: 'Es un poco largo: resúmelo y mándanos el resto por WhatsApp',
  generico: 'Revisa este dato',
} as const

/** Acepta 62, "62", "62,5" o "62.5". Vacío = sin dato. */
const numero = (max: number) =>
  z.preprocess(
    (v) => {
      if (v === '' || v === null || v === undefined) return undefined
      if (typeof v === 'string') {
        const limpio = v.trim().replace(/\s/g, '').replace(',', '.')
        return limpio === '' ? undefined : Number(limpio)
      }
      return v
    },
    z.number({ error: ERRORES.medida }).positive({ error: ERRORES.medida }).max(max, { error: ERRORES.medida }),
  )

const texto = (max: number) =>
  z.preprocess(
    (v) => (typeof v === 'string' ? v.trim() : v),
    z.string({ error: ERRORES.generico }).max(max, { error: ERRORES.largoTexto }),
  )

const textoOpcional = (max: number) =>
  z.preprocess((v) => (typeof v === 'string' && v.trim() === '' ? undefined : v), texto(max).optional())

const opcion = <T extends Record<string, unknown>>(o: T) => z.enum(claves(o), { error: ERRORES.opcion })

const casilla = z.preprocess((v) => v === true || v === 'true' || v === 'on' || v === '1', z.boolean())

// --- Contacto -----------------------------------------------------------------------------------

export const esquemaContacto = z.object({
  nombre: z.preprocess(
    (v) => (typeof v === 'string' ? v.trim() : v),
    z.string({ error: ERRORES.nombre }).min(1, { error: ERRORES.nombre }).max(80, { error: ERRORES.largoTexto }),
  ),
  telefono: z.preprocess(
    (v) => (typeof v === 'string' && v.trim() === '' ? undefined : v),
    z
      .string()
      .trim()
      .refine((t) => /^\+?[\d\s.()-]+$/.test(t) && t.replace(/\D/g, '').length >= 9 && t.replace(/\D/g, '').length <= 15, {
        error: ERRORES.telefono,
      })
      .optional(),
  ),
  email: z.preprocess(
    (v) => (typeof v === 'string' && v.trim() === '' ? undefined : v),
    z.string().trim().max(120, { error: ERRORES.email }).pipe(z.email({ error: ERRORES.email })).optional(),
  ),
  prefiere: z.enum(PREFIERE, { error: ERRORES.opcion }).optional(),
  franja: z.enum(FRANJAS, { error: ERRORES.opcion }).nullish(),
  codigo_postal: z.preprocess(
    (v) => (typeof v === 'string' && v.trim() === '' ? undefined : v),
    z
      .string()
      .trim()
      .regex(/^\d{5}$/, { error: ERRORES.codigoPostal })
      .optional(),
  ),
  profesional: casilla.default(false),
  empresa: textoOpcional(120),
})

// --- Datos de cada producto ---------------------------------------------------------------------

export const esquemaEncimera = z.object({
  uso: opcion(USOS).optional(),
  material: opcion(MATERIALES_ENCIMERA).default('aconsejadme'),
  especie: opcion(ESPECIES).nullish(),
  forma: opcion(FORMAS).default('recta'),
  tramos_cm: z.array(numero(1000)).max(4).default([]),
  fondo_cm: numero(300).optional(),
  // Grosores sin confirmar: texto libre con «aconsejadme» por defecto (recorridos.md §2).
  grosor: texto(40).default('aconsejadme'),
  huecos: z.array(opcion(HUECOS)).max(4).default(['no_lo_se']),
  solo_corte: casilla.default(false),
  entrega: opcion(ENTREGAS_ENCIMERA).default('no_lo_se'),
})

export const esquemaPieza = z.object({
  uds: z.preprocess(
    (v) => (typeof v === 'string' && v.trim() !== '' ? Number(v) : v),
    z.number({ error: ERRORES.medida }).int({ error: ERRORES.medida }).min(1, { error: ERRORES.medida }).max(999),
  ),
  largo_mm: numero(5000),
  ancho_mm: numero(5000),
  canto: opcion(CANTOS_PIEZA).default('ninguno'),
  canto_otro: textoOpcional(80),
  veta: opcion(VETAS).nullish(),
})

export const esquemaCorte = z.object({
  entrada: opcion(ENTRADAS_CORTE),
  tablero: opcion(TABLEROS).optional(),
  grosor: opcion(GROSORES_CORTE).optional(),
  decorado: textoOpcional(80),
  canto: opcion(CANTOS_CORTE).optional(),
  mecanizado: z.array(opcion(MECANIZADOS)).max(5).default([]),
  mecanizado_otro: textoOpcional(200),
  tablero_propio: casilla.default(false),
  // Fecha (AAAA-MM-DD) o «sin_prisa».
  para_cuando: z
    .string()
    .regex(/^(sin_prisa|\d{4}-\d{2}-\d{2})$/, { error: ERRORES.generico })
    .default('sin_prisa'),
  entrega: opcion(ENTREGAS_CORTE).default('recoger'),
  piezas: z.array(esquemaPieza).max(200, { error: 'Son muchas piezas: mándalas mejor en un archivo Excel' }).default([]),
  idea: textoOpcional(1000),
})

export const esquemaMedidas = z.object({
  ancho: numero(500).optional(),
  alto: numero(300).optional(),
  fondo: numero(100).optional(),
})

export const esquemaCubrerradiador = z.object({
  modelo: opcion(MODELOS_CUBRE).default('aconsejadme'),
  radiador_cm: esquemaMedidas.default({}),
  // Lo calcula el front con la regla del modelo; el servidor lo vuelve a calcular si tiene la regla.
  mueble_cm: esquemaMedidas.nullish(),
  acabado: opcion(ACABADOS_CUBRE).default('aconsejadme'),
  color_madera: textoOpcional(60),
  rodapie: opcion(RODAPIE).default('no_lo_se'),
  instalado: casilla.default(true),
})

export const esquemaGeneral = z.object({
  texto: textoOpcional(2000),
})

// --- Pedido completo ----------------------------------------------------------------------------

const base = {
  origen: z.preprocess(
    (v) => (typeof v === 'string' && v.trim() === '' ? undefined : v),
    z.url({ protocol: /^https?$/ }).max(300).optional(),
  ),
  canal: z.enum(CANALES, { error: ERRORES.opcion }).default('web'),
  contacto: esquemaContacto,
  comentario: textoOpcional(2000),
}

export const esquemaPedido = z.discriminatedUnion(
  'producto',
  [
    z.object({ producto: z.literal('encimera'), ...base, datos: esquemaEncimera }),
    z.object({ producto: z.literal('corte'), ...base, datos: esquemaCorte }),
    z.object({ producto: z.literal('cubrerradiador'), ...base, datos: esquemaCubrerradiador.default({}) }),
    z.object({ producto: z.literal('general'), ...base, datos: esquemaGeneral.default({}) }),
  ],
  { error: 'Elige qué producto quieres' },
)

export type EntradaPedido = z.input<typeof esquemaPedido>
export type DatosPedido = z.output<typeof esquemaPedido>
export type DatosEncimera = z.output<typeof esquemaEncimera>
export type DatosCorte = z.output<typeof esquemaCorte>
export type DatosCubrerradiador = z.output<typeof esquemaCubrerradiador>
export type DatosGeneral = z.output<typeof esquemaGeneral>
export type Pieza = z.output<typeof esquemaPieza>

/** Adjunto ya aceptado: lo rellena el servidor (o el front en la demo), nunca lo manda el cliente. */
export interface Adjunto {
  nombre: string
  tipo: string
  bytes: number
}

/** Pedido tal como lo guarda y lo cuenta el servidor (recorridos.md §8). */
export interface Pedido extends DatosPedido {
  ref: string
  fecha: string
  adjuntos: Adjunto[]
}

export type ErroresCampo = Record<string, string>

const tieneLargo = (d: DatosEncimera) => d.tramos_cm.length > 0 && d.tramos_cm[0] > 0
const radiadorCompleto = (d: DatosCubrerradiador) =>
  Boolean(d.radiador_cm.ancho && d.radiador_cm.alto && d.radiador_cm.fondo)

/**
 * Lo mínimo para dar precio, producto a producto. Devuelve los errores por campo (vacío = vale).
 * `adjuntos` = número de archivos que acompañan al pedido.
 */
export function reglasMinimas(p: DatosPedido, adjuntos: number): ErroresCampo {
  const e: ErroresCampo = {}
  const c = p.contacto
  const hayFoto = adjuntos > 0

  // Por la web hace falta teléfono o email (por WhatsApp ya lo ve MEGA en el chat). §1.5
  if (p.canal === 'web' && !c.telefono && !c.email) e['contacto.telefono'] = ERRORES.contacto
  if ((c.prefiere === 'llamada' || c.franja) && !c.telefono) e['contacto.telefono'] = ERRORES.telefonoLlamada
  if (c.prefiere === 'email' && !c.email) e['contacto.email'] = ERRORES.email

  switch (p.producto) {
    case 'encimera': {
      const d = p.datos
      if (!tieneLargo(d) && !hayFoto) e['datos.tramos_cm.0'] = ERRORES.largo
      if ((d.entrega === 'llevar' || d.entrega === 'instalada') && !c.codigo_postal)
        e['contacto.codigo_postal'] = ERRORES.codigoPostal
      break
    }
    case 'corte': {
      const d = p.datos
      if (d.entrada === 'archivo' && !hayFoto) e.adjuntos = ERRORES.archivo
      if (d.entrada === 'piezas') {
        if (d.piezas.length === 0) e['datos.piezas'] = ERRORES.pieza
        if (!d.tablero) e['datos.tablero'] = ERRORES.tablero
      }
      // Entrada C: vale la foto o una frase (recorridos.md §3 pide foto; aceptamos también solo texto
      // para no perder el pedido: el taller puede pedir el boceto al contestar).
      if (d.entrada === 'idea' && !hayFoto && !(d.idea && d.idea.length >= 10)) e['datos.idea'] = ERRORES.idea
      if (d.entrega === 'llevar' && !c.codigo_postal) e['contacto.codigo_postal'] = ERRORES.codigoPostal
      break
    }
    case 'cubrerradiador': {
      const d = p.datos
      if (!radiadorCompleto(d) && !hayFoto) e['datos.radiador_cm'] = ERRORES.medidaRadiador
      if (d.instalado && !c.codigo_postal) e['contacto.codigo_postal'] = ERRORES.codigoPostal
      break
    }
    case 'general': {
      if (!p.datos.texto && !hayFoto) e['datos.texto'] = ERRORES.consulta
      break
    }
  }
  return e
}

export type ResultadoValidacion =
  | { ok: true; pedido: DatosPedido }
  | { ok: false; campos: ErroresCampo }

/** Valida la forma de los datos y el mínimo de cada producto. Un error por campo, el primero. */
export function validarPedido(entrada: unknown, opciones: { adjuntos?: number } = {}): ResultadoValidacion {
  const r = esquemaPedido.safeParse(entrada)
  if (!r.success) {
    const campos: ErroresCampo = {}
    for (const issue of r.error.issues) {
      const ruta = issue.path.map(String).join('.') || 'pedido'
      if (campos[ruta]) continue
      const propio = Object.values(ERRORES).includes(issue.message as never) || issue.message.startsWith('Son muchas') || issue.message.startsWith('Elige qué')
      campos[ruta] = propio ? issue.message : issue.code === 'invalid_value' ? ERRORES.opcion : ERRORES.generico
    }
    return { ok: false, campos }
  }
  const campos = reglasMinimas(r.data, opciones.adjuntos ?? 0)
  if (Object.keys(campos).length > 0) return { ok: false, campos }
  return { ok: true, pedido: r.data }
}
