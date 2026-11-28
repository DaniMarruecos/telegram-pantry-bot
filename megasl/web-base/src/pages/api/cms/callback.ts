// GET /api/cms/callback — GitHub vuelve aquí con el código; se cambia por el token del panel.
import type { APIRoute } from 'astro'
import { getSecret } from 'astro:env/server'
import { DOMINIOS_CMS, vueltaCms } from '../../../lib/servidor/cms-auth'

export const prerender = false

export const GET: APIRoute = ({ request }) =>
  vueltaCms(request, {
    clientId: getSecret('GITHUB_OAUTH_CLIENT_ID') ?? null,
    clientSecret: getSecret('GITHUB_OAUTH_CLIENT_SECRET') ?? null,
    dominios: DOMINIOS_CMS,
  })
