// Inicio de sesión del panel de contenidos (Sveltia CMS) con GitHub, servido por la propia web:
// así no hace falta un Worker de Cloudflare aparte (sveltia/sveltia-cms-auth hace lo mismo allí).
// Protocolo de Sveltia/Decap: el panel abre /api/cms/auth?provider=github&site_id=<dominio> en una
// ventana; aquí se redirige a GitHub; GitHub vuelve a /api/cms/callback con un código; se cambia por
// un token y la ventana se lo pasa al panel con postMessage («authorization:github:success:{…}»).
// Variables (por nombre): GITHUB_OAUTH_CLIENT_ID, GITHUB_OAUTH_CLIENT_SECRET.

export const COOKIE_CSRF = 'cms_csrf'

/** site_id que manda Sveltia: el dominio desde el que se abre /admin/. */
export const DOMINIOS_CMS = ['www.megasl.com', 'megasl.com', 'localhost']

export interface ConfigCms {
  clientId: string | null
  clientSecret: string | null
  /** Dominios desde los que se puede abrir el panel (site_id que manda Sveltia). */
  dominios: string[]
  /** «repo» si el repositorio es privado; «public_repo» si es público. */
  scope?: string
}

function cookies(request: Request): Record<string, string> {
  return Object.fromEntries(
    (request.headers.get('cookie') ?? '')
      .split(';')
      .map((c) => c.trim().split('='))
      .filter((p) => p.length === 2)
      .map(([k, v]) => [k, decodeURIComponent(v)]),
  )
}

function paginaResultado(estado: 'success' | 'error', contenido: Record<string, string>, origen: string, borrarCookie: boolean): Response {
  const mensaje = `authorization:github:${estado}:${JSON.stringify({ provider: 'github', ...contenido })}`
  // JSON dentro de <script>: se escapan «<» para que nada cierre la etiqueta.
  const js = (v: string) => JSON.stringify(v).replace(/</g, '\\u003c')
  const html = `<!doctype html><html lang="es"><head><meta charset="utf-8"><title>Entrando en el panel</title></head>
<body><p>${estado === 'success' ? 'Entrando en el panel…' : 'No se ha podido entrar. Cierra esta ventana y vuelve a probar.'}</p>
<script>(() => {
  const origen = ${js(origen)};
  const mensaje = ${js(mensaje)};
  window.addEventListener('message', ({ data, origin }) => {
    if (data === 'authorizing:github' && origin === origen) window.opener?.postMessage(mensaje, origen);
  });
  window.opener?.postMessage('authorizing:github', origen);
})();</script></body></html>`
  const headers: Record<string, string> = {
    'Content-Type': 'text/html; charset=utf-8',
    'Cache-Control': 'no-store',
    'Referrer-Policy': 'no-referrer',
  }
  if (borrarCookie) headers['Set-Cookie'] = `${COOKIE_CSRF}=; HttpOnly; Path=/api/cms; Max-Age=0; SameSite=Lax; Secure`
  return new Response(html, { status: estado === 'success' ? 200 : 400, headers })
}

export function inicioCms(request: Request, config: ConfigCms): Response {
  const url = new URL(request.url)
  const origen = url.origin
  if (url.searchParams.get('provider') !== 'github') return paginaResultado('error', { error: 'Solo GitHub' }, origen, false)
  const sitio = url.searchParams.get('site_id') ?? ''
  if (!config.dominios.includes(sitio)) return paginaResultado('error', { error: 'Dominio no permitido' }, origen, false)
  if (!config.clientId || !config.clientSecret) return paginaResultado('error', { error: 'Falta configurar GitHub' }, origen, false)

  const estado = crypto.randomUUID().replaceAll('-', '')
  const destino = new URL('https://github.com/login/oauth/authorize')
  destino.searchParams.set('client_id', config.clientId)
  destino.searchParams.set('redirect_uri', `${origen}/api/cms/callback`)
  destino.searchParams.set('scope', config.scope ?? 'repo')
  destino.searchParams.set('state', estado)
  return new Response(null, {
    status: 302,
    headers: {
      Location: destino.toString(),
      'Set-Cookie': `${COOKIE_CSRF}=${estado}; HttpOnly; Path=/api/cms; Max-Age=600; SameSite=Lax; Secure`,
      'Cache-Control': 'no-store',
    },
  })
}

export async function vueltaCms(request: Request, config: ConfigCms, fetcher: typeof fetch = fetch): Promise<Response> {
  const url = new URL(request.url)
  const origen = url.origin
  const codigo = url.searchParams.get('code')
  const estado = url.searchParams.get('state')
  const esperado = cookies(request)[COOKIE_CSRF]
  if (!codigo || !estado || !esperado || estado !== esperado)
    return paginaResultado('error', { error: 'La sesión ha caducado. Vuelve a entrar.' }, origen, true)
  if (!config.clientId || !config.clientSecret) return paginaResultado('error', { error: 'Falta configurar GitHub' }, origen, true)

  let token: string | undefined
  try {
    const r = await fetcher('https://github.com/login/oauth/access_token', {
      method: 'POST',
      headers: { Accept: 'application/json', 'Content-Type': 'application/json' },
      body: JSON.stringify({ client_id: config.clientId, client_secret: config.clientSecret, code: codigo, redirect_uri: `${origen}/api/cms/callback` }),
    })
    const datos = (await r.json()) as { access_token?: string }
    token = datos.access_token
  } catch {
    token = undefined
  }
  if (!token) return paginaResultado('error', { error: 'GitHub no ha dado acceso' }, origen, true)
  return paginaResultado('success', { token }, origen, true)
}
