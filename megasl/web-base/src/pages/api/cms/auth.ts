// GET /api/cms/auth — inicio de sesión del panel de contenidos con GitHub (ver lib/servidor/cms-auth.ts).
import type { APIRoute } from 'astro'
import { getSecret } from 'astro:env/server'
import { DOMINIOS_CMS, inicioCms } from '../../../lib/servidor/cms-auth'

export const prerender = false

export const GET: APIRoute = ({ request }) =>
  inicioCms(request, {
    clientId: getSecret('GITHUB_OAUTH_CLIENT_ID') ?? null,
    clientSecret: getSecret('GITHUB_OAUTH_CLIENT_SECRET') ?? null,
    dominios: DOMINIOS_CMS,
  })
