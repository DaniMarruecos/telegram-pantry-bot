// GET /api/altcha — reto ALTCHA para el widget del formulario (`<altcha-widget challenge="/api/altcha">`, altcha 3.x).
import type { APIRoute } from 'astro'
import { crearReto } from '../../lib/servidor/antispam'
import { config } from '../../lib/servidor/entorno'

export const prerender = false

export const GET: APIRoute = async () => {
  const c = config()
  if (!c.altchaClave || c.altchaClave.length < 32)
    return new Response(JSON.stringify({ ok: false, error: 'no_disponible' }), {
      status: 503,
      headers: { 'Content-Type': 'application/json; charset=utf-8', 'Cache-Control': 'no-store' },
    })
  const reto = await crearReto(c.altchaClave, c.altchaCoste)
  return new Response(JSON.stringify(reto), {
    headers: { 'Content-Type': 'application/json; charset=utf-8', 'Cache-Control': 'no-store' },
  })
}
