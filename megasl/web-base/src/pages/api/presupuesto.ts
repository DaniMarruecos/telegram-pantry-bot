// POST /api/presupuesto — recibe el pedido de presupuesto. La lógica está en src/lib/servidor/presupuesto.ts.
import type { APIRoute } from 'astro'
import { ipCliente } from '../../lib/servidor/antispam'
import { dependencias } from '../../lib/servidor/entorno'
import { manejarPresupuesto } from '../../lib/servidor/presupuesto'

export const prerender = false

export const POST: APIRoute = async ({ request, clientAddress }) => {
  const deps = await dependencias()
  const ip = ipCliente(request.headers, clientAddress, deps.config.proxySaltos)
  return manejarPresupuesto(request, ip, deps)
}

export const ALL: APIRoute = () =>
  new Response(JSON.stringify({ ok: false, error: 'metodo' }), {
    status: 405,
    headers: { Allow: 'POST', 'Content-Type': 'application/json; charset=utf-8' },
  })
