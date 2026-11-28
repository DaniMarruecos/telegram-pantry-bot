// Configuración del back leída de variables de entorno POR NOMBRE. Aquí no hay ni un valor secreto:
// los pone quien despliega, en el panel del alojamiento o en un .env que nunca se sube (ver LEEME.md).
// `leer` se inyecta para poder probar sin tocar process.env (los endpoints pasan getSecret de astro:env).

export type Lector = (nombre: string) => string | undefined

export const VARIABLES = {
  /** smtp | resend | consola (solo desarrollo: escribe el email en el registro). Sin valor: envío por web apagado. */
  transporte: 'EMAIL_TRANSPORTE',
  destino: 'EMAIL_DESTINO',
  remitente: 'EMAIL_REMITENTE',
  acuse: 'EMAIL_ACUSE',
  smtpHost: 'SMTP_HOST',
  smtpPuerto: 'SMTP_PUERTO',
  /** tls (465) | starttls (587, por defecto) | ninguna (solo para probar con un servidor local). */
  smtpSeguridad: 'SMTP_SEGURIDAD',
  smtpUsuario: 'SMTP_USUARIO',
  smtpClave: 'SMTP_CLAVE',
  resendClave: 'RESEND_API_KEY',
  altchaClave: 'ALTCHA_HMAC_KEY',
  altchaCoste: 'ALTCHA_COSTE',
  limiteHora: 'LIMITE_ENVIOS_HORA',
  limiteDia: 'LIMITE_ENVIOS_DIA',
  proxySaltos: 'PROXY_SALTOS',
  adjuntosDir: 'ADJUNTOS_DIR',
  githubId: 'GITHUB_OAUTH_CLIENT_ID',
  githubSecreto: 'GITHUB_OAUTH_CLIENT_SECRET',
} as const

export type Transporte = 'smtp' | 'resend' | 'consola'

export interface ConfigBack {
  transporte: Transporte | null
  destino: string | null
  remitente: string | null
  acuse: boolean
  smtp: { host: string; puerto: number; seguridad: 'tls' | 'starttls' | 'ninguna'; usuario?: string; clave?: string } | null
  resendClave: string | null
  altchaClave: string | null
  altchaCoste: number
  limiteHora: number
  limiteDia: number
  proxySaltos: number
  adjuntosDir: string | null
  /** Lo que falta para que el envío por la web funcione (nombres de variable, nunca valores). */
  faltan: string[]
}

const entero = (v: string | undefined, porDefecto: number, min = 0) => {
  const n = v === undefined || v.trim() === '' ? NaN : Number(v)
  return Number.isInteger(n) && n >= min ? n : porDefecto
}

export function leerConfig(leer: Lector): ConfigBack {
  const v = (k: keyof typeof VARIABLES) => {
    const x = leer(VARIABLES[k])
    return x === undefined || x.trim() === '' ? null : x.trim()
  }
  const t = v('transporte')?.toLowerCase() ?? null
  const transporte: Transporte | null = t === 'smtp' || t === 'resend' || t === 'consola' ? t : null
  const faltan: string[] = []
  if (!transporte) faltan.push(VARIABLES.transporte)
  if (!v('destino')) faltan.push(VARIABLES.destino)
  if (!v('remitente')) faltan.push(VARIABLES.remitente)
  const altchaClave = v('altchaClave')
  if (!altchaClave || altchaClave.length < 32) faltan.push(`${VARIABLES.altchaClave} (32 caracteres o más)`)

  let smtp: ConfigBack['smtp'] = null
  if (transporte === 'smtp') {
    const host = v('smtpHost')
    if (!host) faltan.push(VARIABLES.smtpHost)
    else {
      const puerto = entero(v('smtpPuerto') ?? undefined, 587, 1)
      const s = v('smtpSeguridad')?.toLowerCase()
      const seguridad = s === 'tls' || s === 'starttls' || s === 'ninguna' ? s : puerto === 465 ? 'tls' : 'starttls'
      smtp = { host, puerto, seguridad, usuario: v('smtpUsuario') ?? undefined, clave: v('smtpClave') ?? undefined }
    }
  }
  const resendClave = v('resendClave')
  if (transporte === 'resend' && !resendClave) faltan.push(VARIABLES.resendClave)

  return {
    transporte,
    destino: v('destino'),
    remitente: v('remitente'),
    acuse: (v('acuse') ?? 'si').toLowerCase() !== 'no',
    smtp,
    resendClave,
    altchaClave,
    altchaCoste: entero(v('altchaCoste') ?? undefined, 2000, 100),
    limiteHora: entero(v('limiteHora') ?? undefined, 5, 1),
    limiteDia: entero(v('limiteDia') ?? undefined, 20, 1),
    proxySaltos: entero(v('proxySaltos') ?? undefined, 0, 0),
    adjuntosDir: v('adjuntosDir'),
    faltan,
  }
}
