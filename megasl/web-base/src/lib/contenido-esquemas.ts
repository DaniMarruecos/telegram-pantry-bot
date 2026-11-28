// Esquemas de las colecciones de contenido (src/content.config.ts). Están aparte para que los tests
// validen los YAML sin arrancar Astro. Nombres de campo en español y sin tildes, como en el panel.
import { z } from 'astro/zod'
import { MODELOS_CUBRE, claves } from './pedido/opciones'

const DIAS = ['lunes', 'martes', 'miercoles', 'jueves', 'viernes', 'sabado', 'domingo'] as const
const hora = z.string().regex(/^([01]\d|2[0-3]):[0-5]\d$/, 'Hora como 09:00')

/** Precio publicado. `confirmado: false` = el front no lo da como firme ni lo mete en datos estructurados. */
const precio = z.object({
  importe: z.number().positive(),
  unidad: z.string().default('unidad'),
  /** null = sin confirmar si lleva IVA. */
  iva_incluido: z.boolean().nullable().default(null),
  desde: z.boolean().default(false),
  nota: z.string().optional(),
})

const fuente = {
  fuente: z.string().optional(),
  fecha_dato: z.coerce.date().optional(),
  confirmado: z.boolean().default(false),
}

export const esquemas = {
  negocio: z.object({
    nombre: z.string(),
    marca: z.string(),
    razon_social: z.string(),
    cif: z.string(),
    desde: z.number().int(),
    direccion: z.string(),
    codigo_postal: z.string(),
    ciudad: z.string(),
    barrio: z.string(),
    telefono: z.string(),
    email: z.email(),
    whatsapp: z.string().nullable().default(null),
    whatsapp_confirmado: z.boolean().default(false),
    mapa: z.url(),
    geo: z.object({ lat: z.number(), lng: z.number() }).nullable().default(null),
    horario: z
      .array(
        z.object({
          dia: z.enum(DIAS),
          tramos: z.array(z.object({ abre: hora, cierra: hora })).default([]),
        }),
      )
      .default([]),
    horario_confirmado: z.boolean().default(false),
    horario_nota: z.string().optional(),
    cita_previa: z.string().optional(),
    plazo_respuesta: z.string().optional(),
    otras_webs: z.array(z.url()).default([]),
  }),

  textos: z.object({
    aviso: z.string().optional(),
    formulario_intro: z.string().optional(),
    formulario_privacidad: z.string().optional(),
    recibido_titulo: z.string().optional(),
    recibido_texto: z.string().optional(),
  }),

  producto: z.object({
    titulo: z.string(),
    ruta: z.string().regex(/^\/[a-z0-9/-]*\/$/, 'Ruta como /encimeras/'),
    resumen: z.string().optional(),
    precios: z.array(precio.extend({ concepto: z.string() })).default([]),
    plazo: z.string().optional(),
    zona: z.string().optional(),
    orden: z.number().int().default(0),
    publicado: z.boolean().default(true),
    ...fuente,
  }),

  material: z.object({
    nombre: z.string(),
    familia: z.enum(['melamina', 'compacto', 'mdf', 'aglomerado', 'rechapado', 'contrachapado', 'osb', 'alistonado', 'canto', 'otro']),
    formatos: z
      .array(
        z.object({
          largo_mm: z.number().positive(),
          ancho_mm: z.number().positive(),
          grosor_mm: z.number().positive(),
          precio: precio.optional(),
        }),
      )
      .default([]),
    decorados: z.array(z.object({ nombre: z.string(), color: z.string().regex(/^#[0-9a-f]{6}$/i).optional(), veta: z.boolean().default(false) })).default([]),
    precio: precio.optional(),
    notas: z.string().optional(),
    orden: z.number().int().default(0),
    ...fuente,
  }),

  cubrerradiador: z.object({
    nombre: z.string(),
    clave: z.enum(claves(MODELOS_CUBRE)),
    /** Centímetros que se suman a cada medida del radiador. null = sin regla publicada. */
    suma_cm: z
      .object({ ancho: z.number().nullable().default(null), alto: z.number().nullable().default(null), fondo: z.number().nullable().default(null) })
      .default({ ancho: null, alto: null, fondo: null }),
    orden: z.number().int().default(0),
    ...fuente,
  }),
}

export type Negocio = z.output<typeof esquemas.negocio>
export { DIAS }
