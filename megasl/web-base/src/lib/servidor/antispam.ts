// Antispam sin cookies ni servicios de terceros (recorridos.md §1.7):
// 1. ALTCHA autoalojado (prueba de trabajo, MIT, altcha-org/altcha): el navegador resuelve un reto
//    firmado por este servidor; nadie fuera de MEGA ve los datos del visitante.
// 2. Campo trampa (honeypot): invisible para personas; si llega relleno, es un robot.
// 3. Límite de envíos por IP (por hora y por día), en memoria del proceso.
import { CappedMap, createChallenge, randomInt, verifySolution, type Challenge, type Solution } from 'altcha-lib'
import { deriveKey } from 'altcha-lib/algorithms/pbkdf2'

/** Nombre del campo trampa. Suena a dato real para que los robots lo rellenen. */
export const CAMPO_TRAMPA = 'web_empresa'
/** Nombre del campo que trae la solución del widget ALTCHA (el valor por defecto del widget). */
export const CAMPO_ALTCHA = 'altcha'

const CADUCIDAD_MS = 20 * 60 * 1000 // tiempo para rellenar el formulario con el reto ya resuelto

/** Las dos claves HMAC salen de la misma variable (ALTCHA_HMAC_KEY), separadas por derivación. */
async function claves(maestra: string) {
  const enc = new TextEncoder()
  const k = await crypto.subtle.importKey('raw', enc.encode(maestra), { name: 'HMAC', hash: 'SHA-256' }, false, ['sign'])
  const hex = async (etiqueta: string) =>
    Array.from(new Uint8Array(await crypto.subtle.sign('HMAC', k, enc.encode(etiqueta))), (b) => b.toString(16).padStart(2, '0')).join('')
  return { firma: await hex('altcha-firma'), clave: await hex('altcha-clave') }
}

export async function crearReto(maestra: string, coste: number, ahora = Date.now()): Promise<Challenge> {
  const { firma, clave } = await claves(maestra)
  return createChallenge({
    algorithm: 'PBKDF2/SHA-256',
    cost: coste,
    counter: randomInt(3000, 1000),
    deriveKey,
    expiresAt: new Date(ahora + CADUCIDAD_MS),
    hmacSignatureSecret: firma,
    hmacKeySignatureSecret: clave,
  })
}

/** Retos ya usados: un mismo reto resuelto no sirve para dos envíos. */
const usados = new CappedMap<string, number>({ maxSize: 10_000 })

export type ResultadoAltcha = { ok: true } | { ok: false; motivo: 'falta' | 'invalido' | 'caducado' | 'repetido' }

export async function comprobarAltcha(carga: string | null | undefined, maestra: string): Promise<ResultadoAltcha> {
  if (!carga) return { ok: false, motivo: 'falta' }
  let datos: { challenge?: Challenge; solution?: Solution }
  try {
    datos = JSON.parse(atob(carga))
  } catch {
    return { ok: false, motivo: 'invalido' }
  }
  if (!datos?.challenge?.parameters || !datos.solution) return { ok: false, motivo: 'invalido' }
  const { firma, clave } = await claves(maestra)
  let r
  try {
    r = await verifySolution({
      challenge: datos.challenge,
      solution: datos.solution,
      deriveKey,
      hmacSignatureSecret: firma,
      hmacKeySignatureSecret: clave,
    })
  } catch {
    return { ok: false, motivo: 'invalido' }
  }
  if (r.expired) return { ok: false, motivo: 'caducado' }
  if (!r.verified) return { ok: false, motivo: 'invalido' }
  if (!usados.setIfAbsent(datos.challenge.parameters.nonce, Date.now())) return { ok: false, motivo: 'repetido' }
  return { ok: true }
}

/** true si el campo trampa trae algo. */
export function esRobot(valorTrampa: unknown): boolean {
  return typeof valorTrampa === 'string' ? valorTrampa.trim() !== '' : valorTrampa != null
}

// --- Límite de envíos ---------------------------------------------------------------------------

export class LimiteEnvios {
  private registros = new Map<string, number[]>()
  constructor(
    private porHora: number,
    private porDia: number,
  ) {}

  /** Apunta un intento y dice si cabe. Devuelve los segundos de espera si no cabe. */
  intentar(clave: string, ahora = Date.now()): { ok: true } | { ok: false; esperaSegundos: number } {
    const hora = 3600_000
    const dia = 24 * hora
    const lista = (this.registros.get(clave) ?? []).filter((t) => ahora - t < dia)
    const enHora = lista.filter((t) => ahora - t < hora)
    if (enHora.length >= this.porHora) return { ok: false, esperaSegundos: Math.ceil((enHora[0] + hora - ahora) / 1000) }
    if (lista.length >= this.porDia) return { ok: false, esperaSegundos: Math.ceil((lista[0] + dia - ahora) / 1000) }
    lista.push(ahora)
    this.registros.set(clave, lista)
    if (this.registros.size > 50_000) this.limpiar(ahora)
    return { ok: true }
  }

  private limpiar(ahora: number) {
    for (const [k, v] of this.registros) if (v.every((t) => ahora - t >= 24 * 3600_000)) this.registros.delete(k)
  }
}

/**
 * IP del cliente. Con `proxySaltos` = 0 se usa la dirección de la conexión. Detrás de N proxies de
 * confianza (Render, Caddy…) se toma la entrada N-ésima por la derecha de X-Forwarded-For: las de la
 * izquierda las puede inventar el cliente.
 */
export function ipCliente(cabeceras: Headers, direccionConexion: string | undefined, proxySaltos: number): string {
  if (proxySaltos > 0) {
    const xff = (cabeceras.get('x-forwarded-for') ?? '').split(',').map((s) => s.trim()).filter(Boolean)
    const ip = xff[xff.length - proxySaltos]
    if (ip) return ip
  }
  return direccionConexion ?? 'desconocida'
}
