// Transporte de email configurable por variable de entorno (EMAIL_TRANSPORTE):
// - smtp: el buzón del propio dominio (megasl.com tiene el correo en IONOS) con nodemailer.
// - resend: API HTTPS de Resend (útil si el alojamiento bloquea los puertos SMTP).
// - consola: solo para desarrollo; escribe el resumen en el registro y no envía nada.
// Las credenciales llegan en `config`, que las lee por nombre (config.ts). Nunca se registran.
import type { ConfigBack } from './config'

export interface AdjuntoCorreo {
  nombre: string
  tipo: string
  contenido: Uint8Array
}

export interface MensajeCorreo {
  de: string
  para: string
  responderA?: string
  asunto: string
  texto: string
  html: string
  adjuntos?: AdjuntoCorreo[]
}

export interface TransporteCorreo {
  nombre: string
  enviar(m: MensajeCorreo): Promise<void>
}

function base64(u8: Uint8Array): string {
  let s = ''
  for (let i = 0; i < u8.length; i += 0x8000) s += String.fromCharCode(...u8.subarray(i, i + 0x8000))
  return btoa(s)
}

export function transporteSmtp(smtp: NonNullable<ConfigBack['smtp']>): TransporteCorreo {
  let cache: Promise<{ sendMail: (o: object) => Promise<unknown> }> | null = null
  const crear = async () => {
    const { default: nodemailer } = await import('nodemailer')
    return nodemailer.createTransport({
      host: smtp.host,
      port: smtp.puerto,
      secure: smtp.seguridad === 'tls', // 465 = TLS desde el principio
      requireTLS: smtp.seguridad === 'starttls', // 587 = STARTTLS obligatorio
      ignoreTLS: smtp.seguridad === 'ninguna', // solo pruebas locales
      auth: smtp.usuario ? { user: smtp.usuario, pass: smtp.clave } : undefined,
      connectionTimeout: 15_000,
      socketTimeout: 30_000,
    })
  }
  return {
    nombre: 'smtp',
    async enviar(m) {
      cache ??= crear()
      const t = await cache
      await t.sendMail({
        from: m.de,
        to: m.para,
        replyTo: m.responderA,
        subject: m.asunto,
        text: m.texto,
        html: m.html,
        attachments: (m.adjuntos ?? []).map((a) => ({ filename: a.nombre, contentType: a.tipo, content: Buffer.from(a.contenido) })),
      })
    },
  }
}

export function transporteResend(clave: string, fetcher: typeof fetch = fetch): TransporteCorreo {
  return {
    nombre: 'resend',
    async enviar(m) {
      const r = await fetcher('https://api.resend.com/emails', {
        method: 'POST',
        headers: { Authorization: `Bearer ${clave}`, 'Content-Type': 'application/json' },
        body: JSON.stringify({
          from: m.de,
          to: [m.para],
          reply_to: m.responderA,
          subject: m.asunto,
          text: m.texto,
          html: m.html,
          attachments: (m.adjuntos ?? []).map((a) => ({ filename: a.nombre, content: base64(a.contenido), content_type: a.tipo })),
        }),
      })
      if (!r.ok) throw new Error(`Resend respondió ${r.status}`)
    },
  }
}

export function transporteConsola(registro: (s: string) => void = console.info): TransporteCorreo {
  return {
    nombre: 'consola',
    async enviar(m) {
      const adj = (m.adjuntos ?? []).map((a) => `${a.nombre} (${a.contenido.byteLength} B)`).join(', ') || 'ninguno'
      registro(`[correo de prueba] Para: ${m.para}\nAsunto: ${m.asunto}\nAdjuntos: ${adj}\n\n${m.texto}\n`)
    },
  }
}

export function crearTransporte(config: ConfigBack): TransporteCorreo | null {
  switch (config.transporte) {
    case 'smtp':
      return config.smtp ? transporteSmtp(config.smtp) : null
    case 'resend':
      return config.resendClave ? transporteResend(config.resendClave) : null
    case 'consola':
      return transporteConsola()
    default:
      return null
  }
}
