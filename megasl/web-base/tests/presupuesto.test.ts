// Endpoint POST /api/presupuesto con el transporte de email simulado: nunca se envía nada real.
import { beforeEach, describe, expect, it } from 'vitest'
import { LimiteEnvios } from '../src/lib/servidor/antispam'
import { leerConfig } from '../src/lib/servidor/config'
import type { MensajeCorreo, TransporteCorreo } from '../src/lib/servidor/correo'
import { manejarPresupuesto, type Dependencias } from '../src/lib/servidor/presupuesto'
import { archivo, BYTES, CLAVE_ALTCHA, cortePablo, cubreMarta, encimeraLaura, solucionAltcha } from './ayudas'

const ENTORNO: Record<string, string> = {
  EMAIL_TRANSPORTE: 'consola',
  EMAIL_DESTINO: 'taller@example.com',
  EMAIL_REMITENTE: 'Web MEGA <web@example.com>',
  ALTCHA_HMAC_KEY: CLAVE_ALTCHA,
}

class TransporteSimulado implements TransporteCorreo {
  nombre = 'simulado'
  enviados: MensajeCorreo[] = []
  fallar = false
  async enviar(m: MensajeCorreo) {
    if (this.fallar) throw new Error('SMTP caído')
    this.enviados.push(m)
  }
}

let transporte: TransporteSimulado
let eventos: string[]

function deps(entorno = ENTORNO, extra: Partial<Dependencias> = {}): Dependencias {
  const config = leerConfig((k) => entorno[k])
  return {
    config,
    transporte,
    limiteIntentos: new LimiteEnvios(30, 100),
    limiteEnvios: new LimiteEnvios(config.limiteHora, config.limiteDia),
    negocio: { nombre: 'Maderas Eugenio García', telefono: '915 510 262', direccion: 'Calle Mendívil 24, 28038 Madrid', whatsapp: null },
    reglasCubre: { serena: { ancho: 5, alto: 3, fondo: 5 } },
    ahora: () => new Date('2026-11-28T11:40:00Z'),
    registro: (e) => eventos.push(e),
    ...extra,
  }
}

async function peticion(pedido: unknown, opciones: { archivos?: File[]; altcha?: string | null; trampa?: string } = {}) {
  const f = new FormData()
  f.set('pedido', JSON.stringify(pedido))
  const altcha = opciones.altcha === undefined ? await solucionAltcha() : opciones.altcha
  if (altcha) f.set('altcha', altcha)
  f.set('web_empresa', opciones.trampa ?? '')
  for (const a of opciones.archivos ?? []) f.append('adjuntos', a)
  return new Request('http://localhost/api/presupuesto', { method: 'POST', body: f })
}

beforeEach(() => {
  transporte = new TransporteSimulado()
  eventos = []
})

describe('POST /api/presupuesto', () => {
  it('encimera por la web con foto: 201, email a MEGA con el adjunto y acuse al cliente', async () => {
    const pedido = { ...encimeraLaura, canal: 'web', contacto: { nombre: 'Laura', email: 'laura@example.com' } }
    const r = await manejarPresupuesto(await peticion(pedido, { archivos: [archivo('cocina.jpg', BYTES.jpg, 'image/jpeg')] }), '1.1.1.1', deps())
    expect(r.status).toBe(201)
    expect(r.headers.get('cache-control')).toBe('no-store')
    const cuerpo = await r.json()
    expect(cuerpo.ok).toBe(true)
    expect(cuerpo.ref).toMatch(/^ENC-2811-[A-Z0-9]{3}$/)
    expect(cuerpo.fecha).toBe('2026-11-28T12:40:00+01:00')
    expect(cuerpo.acuse).toBe(true)
    expect(cuerpo.resumen).toContain('- Material: compacto')
    expect(cuerpo.whatsapp.texto).toContain(`Foto: va con el pedido ${cuerpo.ref}`)
    expect(cuerpo.whatsapp.enlace).toBeNull() // WhatsApp de MEGA sin confirmar

    expect(transporte.enviados).toHaveLength(2)
    const [aMega, acuse] = transporte.enviados
    expect(aMega.para).toBe('taller@example.com')
    expect(aMega.de).toBe('Web MEGA <web@example.com>')
    expect(aMega.responderA).toBe('laura@example.com')
    expect(aMega.asunto).toBe(`Encimera | compacto | en L 240 + 120 cm | Laura | ${cuerpo.ref}`)
    expect(aMega.adjuntos?.map((a) => a.nombre)).toEqual(['cocina.jpg'])
    expect(aMega.adjuntos?.[0].contenido).toEqual(BYTES.jpg)
    expect(acuse.para).toBe('laura@example.com')
    expect(acuse.asunto).toContain(cuerpo.ref)
    expect(eventos).toContain('presupuesto.enviado')
  })

  it('corte: adjunta el CSV del despiece y no manda acuse si no hay email', async () => {
    const r = await manejarPresupuesto(await peticion(cortePablo), '1.1.1.1', deps())
    expect(r.status).toBe(201)
    const cuerpo = await r.json()
    expect(cuerpo.acuse).toBe(false)
    expect(transporte.enviados).toHaveLength(1)
    const csv = transporte.enviados[0].adjuntos!.find((a) => a.nombre.endsWith('-despiece.csv'))!
    expect(csv.nombre).toBe(`${cuerpo.ref}-despiece.csv`)
    expect(new TextDecoder().decode(csv.contenido)).toContain('1;2;720;560;16;melamina blanca')
  })

  it('cubrerradiador: el servidor calcula el mueble con la regla confirmada', async () => {
    const p = JSON.parse(JSON.stringify(cubreMarta))
    delete p.datos.mueble_cm
    const r = await manejarPresupuesto(await peticion(p), '1.1.1.1', deps())
    const cuerpo = await r.json()
    expect(cuerpo.resumen).toContain('- Radiador: 80 x 65 x 10 cm (mueble: 85 x 68 x 15 cm)')
  })

  it('también acepta JSON sin archivos', async () => {
    const req = new Request('http://localhost/api/presupuesto', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ pedido: cortePablo, altcha: await solucionAltcha(), web_empresa: '' }),
    })
    expect((await manejarPresupuesto(req, '1.1.1.1', deps())).status).toBe(201)
  })

  it('422 con el error de cada campo para el front', async () => {
    const r = await manejarPresupuesto(await peticion({ ...encimeraLaura, canal: 'web', contacto: { nombre: '' }, datos: { tramos_cm: [] } }), '1.1.1.1', deps())
    expect(r.status).toBe(422)
    const cuerpo = await r.json()
    expect(cuerpo.error).toBe('validacion')
    expect(cuerpo.campos['contacto.nombre']).toBe('Dinos tu nombre para saber a quién contestamos')
    expect(transporte.enviados).toHaveLength(0)
  })

  it('422 si un adjunto no vale', async () => {
    const r = await manejarPresupuesto(await peticion(encimeraLaura, { archivos: [archivo('foto.jpg', BYTES.pdf)] }), '1.1.1.1', deps())
    expect(r.status).toBe(422)
    expect((await r.json()).campos.adjuntos).toContain('no parece')
  })

  it('400 sin ALTCHA o con ALTCHA repetido', async () => {
    const sin = await manejarPresupuesto(await peticion(encimeraLaura, { altcha: null }), '1.1.1.1', deps())
    expect(sin.status).toBe(400)
    expect((await sin.json()).error).toBe('antispam')
    const carga = await solucionAltcha()
    const d = deps()
    expect((await manejarPresupuesto(await peticion(encimeraLaura, { altcha: carga }), '1.1.1.1', d)).status).toBe(201)
    expect((await manejarPresupuesto(await peticion(encimeraLaura, { altcha: carga }), '1.1.1.1', d)).status).toBe(400)
  })

  it('campo trampa relleno: responde como si nada y no envía', async () => {
    const r = await manejarPresupuesto(await peticion(encimeraLaura, { trampa: 'http://spam.example' }), '1.1.1.1', deps())
    expect(r.status).toBe(201)
    expect(transporte.enviados).toHaveLength(0)
    expect(eventos).toContain('presupuesto.trampa')
  })

  it('429 al pasar el límite de envíos por IP', async () => {
    const d = deps({ ...ENTORNO, LIMITE_ENVIOS_HORA: '2' })
    for (let i = 0; i < 2; i++) expect((await manejarPresupuesto(await peticion(cortePablo), '9.9.9.9', d)).status).toBe(201)
    const r = await manejarPresupuesto(await peticion(cortePablo), '9.9.9.9', d)
    expect(r.status).toBe(429)
    expect(Number(r.headers.get('retry-after'))).toBeGreaterThan(0)
    expect((await manejarPresupuesto(await peticion(cortePablo), '8.8.8.8', d)).status).toBe(201)
  })

  it('503 si falta configurar el envío (y dice qué variable falta, no su valor)', async () => {
    const r = await manejarPresupuesto(await peticion(encimeraLaura), '1.1.1.1', deps({ ALTCHA_HMAC_KEY: CLAVE_ALTCHA }))
    expect(r.status).toBe(503)
    expect((await r.json()).error).toBe('no_disponible')
    const sinTransporte = await manejarPresupuesto(await peticion(encimeraLaura), '1.1.1.1', { ...deps(), transporte: null })
    expect(sinTransporte.status).toBe(503)
  })

  it('502 si el email falla, con el texto de WhatsApp para no perder el pedido', async () => {
    transporte.fallar = true
    const r = await manejarPresupuesto(await peticion(encimeraLaura), '1.1.1.1', deps())
    expect(r.status).toBe(502)
    const cuerpo = await r.json()
    expect(cuerpo.error).toBe('envio')
    expect(cuerpo.whatsapp.texto).toContain('Os pido precio de una encimera')
    expect(eventos).toContain('presupuesto.envio_fallido')
  })

  it('413 si la petición es demasiado grande y 400 si no se puede leer', async () => {
    const grande = new Request('http://localhost/api/presupuesto', { method: 'POST', headers: { 'content-length': String(50 * 1024 * 1024), 'content-type': 'multipart/form-data; boundary=x' }, body: 'x' })
    expect((await manejarPresupuesto(grande, '1.1.1.1', deps())).status).toBe(413)
    const raro = new Request('http://localhost/api/presupuesto', { method: 'POST', headers: { 'content-type': 'text/plain' }, body: 'hola' })
    expect((await manejarPresupuesto(raro, '1.1.1.1', deps())).status).toBe(400)
  })

  it('405 con otros métodos', async () => {
    const r = await manejarPresupuesto(new Request('http://localhost/api/presupuesto'), '1.1.1.1', deps())
    expect(r.status).toBe(405)
  })

  it('guarda copia de los adjuntos si hay carpeta configurada', async () => {
    const guardados: string[] = []
    const d = deps(ENTORNO, { guardar: async (ref, archivos) => void guardados.push(`${ref}/${archivos[0].nombre}`) })
    const r = await manejarPresupuesto(await peticion(encimeraLaura, { archivos: [archivo('cocina.jpg', BYTES.jpg)] }), '1.1.1.1', d)
    const { ref } = await r.json()
    expect(guardados).toEqual([`${ref}/cocina.jpg`])
  })
})

describe('configuración por variables de entorno', () => {
  it('lista las variables que faltan por nombre', () => {
    const c = leerConfig(() => undefined)
    expect(c.transporte).toBeNull()
    expect(c.faltan).toEqual(['EMAIL_TRANSPORTE', 'EMAIL_DESTINO', 'EMAIL_REMITENTE', 'ALTCHA_HMAC_KEY (32 caracteres o más)'])
  })

  it('SMTP y Resend piden sus propias variables', () => {
    const base = { EMAIL_DESTINO: 'a@b.es', EMAIL_REMITENTE: 'c@d.es', ALTCHA_HMAC_KEY: CLAVE_ALTCHA }
    expect(leerConfig((k) => ({ ...base, EMAIL_TRANSPORTE: 'smtp' })[k]).faltan).toEqual(['SMTP_HOST'])
    expect(leerConfig((k) => ({ ...base, EMAIL_TRANSPORTE: 'resend' })[k]).faltan).toEqual(['RESEND_API_KEY'])
    const smtp = leerConfig((k) => ({ ...base, EMAIL_TRANSPORTE: 'SMTP', SMTP_HOST: 'smtp.example.com', SMTP_PUERTO: '465' })[k])
    expect(smtp.faltan).toEqual([])
    expect(smtp.smtp).toMatchObject({ host: 'smtp.example.com', puerto: 465, seguridad: 'tls' })
  })
})
