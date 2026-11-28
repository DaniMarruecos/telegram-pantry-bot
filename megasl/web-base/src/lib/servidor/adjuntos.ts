// Adjuntos del pedido: fotos (también HEIC del iPhone), PDF y, en corte, Excel, CSV y texto.
// Hasta 5 archivos y 20 MB en total (recorridos.md §1.6). Se comprueba la extensión Y el contenido
// (los primeros bytes), porque el tipo que declara el navegador se puede falsear.

export const LIMITES = {
  archivos: 5,
  bytesTotal: 20 * 1024 * 1024,
  bytesArchivo: 15 * 1024 * 1024,
} as const

type Firma = (b: Uint8Array) => boolean
const empieza = (...bytes: number[]): Firma => (b) => bytes.every((x, i) => b[i] === x)
const ascii = (s: string, desde = 0): Firma => (b) => [...s].every((c, i) => b[desde + i] === c.charCodeAt(0))
const heic: Firma = (b) =>
  ascii('ftyp', 4)(b) && ['heic', 'heix', 'hevc', 'heim', 'heis', 'mif1', 'msf1'].some((m) => ascii(m, 8)(b))
const zip = empieza(0x50, 0x4b, 0x03, 0x04)
const ole = empieza(0xd0, 0xcf, 0x11, 0xe0, 0xa1, 0xb1, 0x1a, 0xe1)
/** Texto plano: sin bytes nulos en el primer bloque. */
const texto: Firma = (b) => !b.subarray(0, 4096).includes(0)

interface Tipo {
  mime: string
  firma: Firma
  /** Solo se aceptan en el pedido de corte (despieces). */
  soloCorte?: boolean
}

export const TIPOS: Record<string, Tipo> = {
  jpg: { mime: 'image/jpeg', firma: empieza(0xff, 0xd8, 0xff) },
  jpeg: { mime: 'image/jpeg', firma: empieza(0xff, 0xd8, 0xff) },
  png: { mime: 'image/png', firma: empieza(0x89, 0x50, 0x4e, 0x47) },
  webp: { mime: 'image/webp', firma: (b) => ascii('RIFF')(b) && ascii('WEBP', 8)(b) },
  heic: { mime: 'image/heic', firma: heic },
  heif: { mime: 'image/heif', firma: heic },
  pdf: { mime: 'application/pdf', firma: ascii('%PDF-') },
  xlsx: { mime: 'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet', firma: zip, soloCorte: true },
  xls: { mime: 'application/vnd.ms-excel', firma: ole, soloCorte: true },
  csv: { mime: 'text/csv', firma: texto, soloCorte: true },
  txt: { mime: 'text/plain', firma: texto, soloCorte: true },
}

/** Para el atributo accept del input (el front lo reutiliza). */
export function aceptados(producto: string): string {
  return Object.entries(TIPOS)
    .filter(([, t]) => producto === 'corte' || !t.soloCorte)
    .map(([ext]) => `.${ext}`)
    .join(',')
}

export interface ArchivoAceptado {
  nombre: string
  tipo: string
  bytes: number
  contenido: Uint8Array
}

export type ResultadoAdjuntos = { ok: true; archivos: ArchivoAceptado[] } | { ok: false; error: string }

/** Nombre seguro: sin rutas ni caracteres raros, con su extensión. */
export function nombreSeguro(nombre: string, ext: string, indice: number): string {
  const base = nombre
    .replace(/\.[^.]*$/, '')
    .normalize('NFD')
    .replace(/[̀-ͯ]/g, '')
    .replace(/[^a-zA-Z0-9_-]+/g, '-')
    .replace(/^-+|-+$/g, '')
    .slice(0, 60)
  return `${base || `adjunto-${indice + 1}`}.${ext}`
}

export async function revisarAdjuntos(archivos: File[], producto: string): Promise<ResultadoAdjuntos> {
  const reales = archivos.filter((f) => f.size > 0)
  if (reales.length > LIMITES.archivos)
    return { ok: false, error: `Puedes mandar hasta ${LIMITES.archivos} archivos. Si tienes más, mándalos por WhatsApp.` }
  const total = reales.reduce((s, f) => s + f.size, 0)
  if (total > LIMITES.bytesTotal)
    return { ok: false, error: 'Los archivos pesan más de 20 MB entre todos. Manda fotos más pequeñas o menos archivos.' }

  const salida: ArchivoAceptado[] = []
  for (const [i, f] of reales.entries()) {
    if (f.size > LIMITES.bytesArchivo) return { ok: false, error: `«${f.name}» pesa más de 15 MB.` }
    const ext = (f.name.split('.').pop() ?? '').toLowerCase()
    const tipo = TIPOS[ext]
    if (!tipo || (tipo.soloCorte && producto !== 'corte'))
      return {
        ok: false,
        error: `«${f.name}» no es un tipo que podamos abrir. Vale: ${aceptados(producto).replaceAll(',', ' ')}.`,
      }
    const contenido = new Uint8Array(await f.arrayBuffer())
    if (!tipo.firma(contenido)) return { ok: false, error: `«${f.name}» no parece un archivo .${ext} válido.` }
    salida.push({ nombre: nombreSeguro(f.name, ext, i), tipo: tipo.mime, bytes: f.size, contenido })
  }
  return { ok: true, archivos: salida }
}
