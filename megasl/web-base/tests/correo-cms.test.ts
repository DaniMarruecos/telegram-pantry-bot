import { describe, expect, it } from 'vitest'
import { transporteConsola, transporteResend } from '../src/lib/servidor/correo'
import { COOKIE_CSRF, inicioCms, vueltaCms } from '../src/lib/servidor/cms-auth'

const mensaje = {
  de: 'Web <web@example.com>',
  para: 'taller@example.com',
  responderA: 'cliente@example.com',
  asunto: 'Prueba',
  texto: 'Hola',
  html: '<p>Hola</p>',
  adjuntos: [{ nombre: 'a.txt', tipo: 'text/plain', contenido: new TextEncoder().encode('hola') }],
}

describe('transporte Resend (fetch simulado)', () => {
  it('manda la clave en la cabecera y los adjuntos en base64', async () => {
    let llamada: { url: string; init: Parameters<typeof fetch>[1] & object } | null = null
    const falso = (async (url: string, init: Parameters<typeof fetch>[1] & object) => {
      llamada = { url, init }
      return new Response('{"id":"1"}', { status: 200 })
    }) as unknown as typeof fetch
    await transporteResend('re_prueba', falso).enviar(mensaje)
    expect(llamada!.url).toBe('https://api.resend.com/emails')
    expect((llamada!.init.headers as Record<string, string>).Authorization).toBe('Bearer re_prueba')
    const cuerpo = JSON.parse(String(llamada!.init.body))
    expect(cuerpo).toMatchObject({ from: mensaje.de, to: [mensaje.para], reply_to: mensaje.responderA, subject: 'Prueba' })
    expect(cuerpo.attachments).toEqual([{ filename: 'a.txt', content: 'aG9sYQ==', content_type: 'text/plain' }])
  })

  it('lanza error si Resend no acepta', async () => {
    const falso = (async () => new Response('no', { status: 422 })) as unknown as typeof fetch
    await expect(transporteResend('x', falso).enviar(mensaje)).rejects.toThrow('422')
  })

  it('el transporte de consola no envía y registra el resumen', async () => {
    const lineas: string[] = []
    await transporteConsola((s) => lineas.push(s)).enviar(mensaje)
    expect(lineas[0]).toContain('Asunto: Prueba')
    expect(lineas[0]).toContain('a.txt (4 B)')
  })
})

describe('inicio de sesión del panel (Sveltia CMS + GitHub)', () => {
  const config = { clientId: 'id-prueba', clientSecret: 'secreto-prueba', dominios: ['www.megasl.com', 'localhost'] }

  it('redirige a GitHub con estado y cookie anti-CSRF', () => {
    const r = inicioCms(new Request('https://www.megasl.com/api/cms/auth?provider=github&site_id=www.megasl.com'), config)
    expect(r.status).toBe(302)
    const destino = new URL(r.headers.get('location')!)
    expect(destino.origin + destino.pathname).toBe('https://github.com/login/oauth/authorize')
    expect(destino.searchParams.get('client_id')).toBe('id-prueba')
    expect(destino.searchParams.get('redirect_uri')).toBe('https://www.megasl.com/api/cms/callback')
    const estado = destino.searchParams.get('state')!
    expect(r.headers.get('set-cookie')).toContain(`${COOKIE_CSRF}=${estado}; HttpOnly`)
  })

  it('rechaza otro dominio y otro proveedor', () => {
    expect(inicioCms(new Request('https://www.megasl.com/api/cms/auth?provider=github&site_id=malo.example'), config).status).toBe(400)
    expect(inicioCms(new Request('https://www.megasl.com/api/cms/auth?provider=gitlab&site_id=www.megasl.com'), config).status).toBe(400)
  })

  it('vuelta: sin estado correcto no hay token', async () => {
    const r = await vueltaCms(new Request('https://www.megasl.com/api/cms/callback?code=abc&state=uno', { headers: { cookie: `${COOKIE_CSRF}=otro` } }), config)
    expect(r.status).toBe(400)
  })

  it('vuelta: cambia el código por el token y lo pasa solo a la propia web', async () => {
    const falso = (async (_url: string, init: Parameters<typeof fetch>[1] & object) => {
      expect(JSON.parse(String(init.body))).toMatchObject({ client_id: 'id-prueba', client_secret: 'secreto-prueba', code: 'abc' })
      return new Response(JSON.stringify({ access_token: 'gho_</script>x' }), { status: 200 })
    }) as unknown as typeof fetch
    const r = await vueltaCms(
      new Request('https://www.megasl.com/api/cms/callback?code=abc&state=e1', { headers: { cookie: `${COOKIE_CSRF}=e1` } }),
      config,
      falso,
    )
    expect(r.status).toBe(200)
    const html = await r.text()
    expect(html).toContain('const origen = "https://www.megasl.com"')
    expect(html).toContain('authorization:github:success:')
    expect(html).not.toContain('</script>x') // escapado
    expect(r.headers.get('cache-control')).toBe('no-store')
  })
})
