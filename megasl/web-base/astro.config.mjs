import { defineConfig, envField } from 'astro/config'
import { fileURLToPath } from 'url'
import compress from 'astro-compress'
import icon from 'astro-icon'
import sitemap from '@astrojs/sitemap'
import node from '@astrojs/node'
import tailwindcss from '@tailwindcss/vite'

// Vite configuration with path aliases and SCSS settings
const viteConfig = {
  css: {
    preprocessorOptions: {
      scss: {
        loadPaths: [fileURLToPath(new URL('./src/assets', import.meta.url))],
        logger: {
          warn: () => {},
        },
      },
    },
  },
  plugins: [tailwindcss()],
  resolve: {
    alias: {
      '@components': fileURLToPath(new URL('./src/components', import.meta.url)),
      '@layouts': fileURLToPath(new URL('./src/layouts', import.meta.url)),
      '@assets': fileURLToPath(new URL('./src/assets', import.meta.url)),
      '@content': fileURLToPath(new URL('./src/content', import.meta.url)),
      '@pages': fileURLToPath(new URL('./src/pages', import.meta.url)),
      '@public': fileURLToPath(new URL('./public', import.meta.url)),
      '@post-images': fileURLToPath(new URL('./public/posts', import.meta.url)),
      '@project-images': fileURLToPath(new URL('./public/projects', import.meta.url)),
      '@utils': fileURLToPath(new URL('./src/utils', import.meta.url)),
      '@theme-config': fileURLToPath(new URL('./theme.config.ts', import.meta.url)),
    },
  },
}

// Variables del back. Solo se declaran por NOMBRE: los valores los pone quien despliega (panel del
// alojamiento o .env, que no se sube). Todas opcionales para que `astro build` funcione sin ellas;
// el endpoint dice qué falta (503) y el front pasa a WhatsApp. Lista y uso: LEEME.md, sección Back.
const secreto = () => envField.string({ context: 'server', access: 'secret', optional: true })
const envSchema = Object.fromEntries(
  [
    'EMAIL_TRANSPORTE',
    'EMAIL_DESTINO',
    'EMAIL_REMITENTE',
    'EMAIL_ACUSE',
    'SMTP_HOST',
    'SMTP_PUERTO',
    'SMTP_SEGURIDAD',
    'SMTP_USUARIO',
    'SMTP_CLAVE',
    'RESEND_API_KEY',
    'ALTCHA_HMAC_KEY',
    'ALTCHA_COSTE',
    'LIMITE_ENVIOS_HORA',
    'LIMITE_ENVIOS_DIA',
    'PROXY_SALTOS',
    'ADJUNTOS_DIR',
    'GITHUB_OAUTH_CLIENT_ID',
    'GITHUB_OAUTH_CLIENT_SECRET',
  ].map((nombre) => [nombre, secreto()]),
)

// https://astro.build/config
// Web estática (output 'static', el valor por defecto) salvo las rutas de src/pages/api/, que llevan
// `prerender = false` y las sirve el adaptador de Node (servidor propio en modo standalone).
export default defineConfig({
  compressHTML: true,
  site: 'https://www.megasl.com',
  output: 'static',
  adapter: node({
    mode: 'standalone',
    // Adjuntos: 20 MB en total + margen para el resto del formulario (lib/servidor/presupuesto.ts).
    bodySizeLimit: 22 * 1024 * 1024,
  }),
  security: {
    checkOrigin: true,
    // Detrás del proxy del alojamiento: solo se fía de X-Forwarded-Host si es uno de estos.
    allowedDomains: [
      { hostname: 'www.megasl.com', protocol: 'https' },
      { hostname: 'megasl.com', protocol: 'https' },
    ],
  },
  env: { schema: envSchema, validateSecrets: false },
  integrations: [compress(), icon(), sitemap({ filter: (page) => !/\/(presupuesto|pendiente)\/$/.test(page) })],
  vite: viteConfig,
})
