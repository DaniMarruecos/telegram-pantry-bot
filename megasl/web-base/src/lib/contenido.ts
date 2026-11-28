// Ayudas para usar las colecciones de contenido desde las páginas y desde el back.
// Funciones puras: reciben los datos ya cargados (getEntry/getCollection) y devuelven lo que hace falta.
import type { Negocio } from './contenido-esquemas'
import { DIAS } from './contenido-esquemas'
import type { DatosNegocio } from './pedido/mensajes'

const NOMBRE_DIA: Record<(typeof DIAS)[number], string> = {
  lunes: 'lunes',
  martes: 'martes',
  miercoles: 'miércoles',
  jueves: 'jueves',
  viernes: 'viernes',
  sabado: 'sábado',
  domingo: 'domingo',
}
const SCHEMA_DIA: Record<(typeof DIAS)[number], string> = {
  lunes: 'Monday',
  martes: 'Tuesday',
  miercoles: 'Wednesday',
  jueves: 'Thursday',
  viernes: 'Friday',
  sabado: 'Saturday',
  domingo: 'Sunday',
}

const h = (t: string) => t.replace(/^0/, '').replace(':00', '')

/** «lunes a jueves, 9–13 y 16–19; viernes, 9–13 y 16–17». Agrupa los días seguidos con el mismo horario. */
export function horarioTexto(horario: Negocio['horario']): string {
  const orden = [...horario].filter((d) => d.tramos.length).sort((a, b) => DIAS.indexOf(a.dia) - DIAS.indexOf(b.dia))
  const grupos: { desde: string; hasta: string; tramos: string; ultimo: number }[] = []
  for (const d of orden) {
    const tramos = d.tramos.map((t) => `${h(t.abre)}–${h(t.cierra)}`).join(' y ')
    const i = DIAS.indexOf(d.dia)
    const g = grupos[grupos.length - 1]
    if (g && g.tramos === tramos && g.ultimo === i - 1) {
      g.hasta = d.dia
      g.ultimo = i
    } else grupos.push({ desde: d.dia, hasta: d.dia, tramos, ultimo: i })
  }
  return grupos
    .map((g) => {
      const dias = g.desde === g.hasta ? NOMBRE_DIA[g.desde as (typeof DIAS)[number]] : `${NOMBRE_DIA[g.desde as (typeof DIAS)[number]]} a ${NOMBRE_DIA[g.hasta as (typeof DIAS)[number]]}`
      return `${dias}, ${g.tramos}`
    })
    .join('; ')
}

/** Lo que necesitan los mensajes del pedido. */
export function negocioParaMensajes(n: Negocio): DatosNegocio & { whatsapp: string | null } {
  return {
    nombre: n.nombre,
    telefono: n.telefono,
    direccion: `${n.direccion}, ${n.codigo_postal} ${n.ciudad}`,
    horario: n.horario.length ? horarioTexto(n.horario) : undefined,
    plazoRespuesta: n.plazo_respuesta,
    sitio: 'megasl.com',
    // Sin confirmar no se usa en producción (recorridos.md §11).
    whatsapp: n.whatsapp_confirmado ? n.whatsapp : null,
  }
}

/**
 * Datos estructurados del negocio (mapa-web.md §8): HardwareStore + HomeAndConstructionBusiness.
 * El horario y las coordenadas solo salen cuando están confirmados. Sin aggregateRating.
 */
export function jsonLdNegocio(n: Negocio, sitio: string): Record<string, unknown> {
  const url = sitio.replace(/\/$/, '') + '/'
  const telefono = '+34' + n.telefono.replace(/\D/g, '').replace(/^34(?=\d{9}$)/, '')
  const nodo: Record<string, unknown> = {
    '@type': ['HardwareStore', 'HomeAndConstructionBusiness'],
    '@id': `${url}#negocio`,
    name: n.nombre,
    alternateName: n.marca,
    legalName: n.razon_social,
    url,
    telephone: telefono,
    email: n.email,
    foundingDate: String(n.desde),
    address: {
      '@type': 'PostalAddress',
      streetAddress: n.direccion,
      postalCode: n.codigo_postal,
      addressLocality: n.ciudad,
      addressRegion: 'Madrid',
      addressCountry: 'ES',
    },
  }
  if (n.geo) nodo.geo = { '@type': 'GeoCoordinates', latitude: n.geo.lat, longitude: n.geo.lng }
  if (n.horario_confirmado && n.horario.length)
    nodo.openingHoursSpecification = n.horario.flatMap((d) =>
      d.tramos.map((t) => ({ '@type': 'OpeningHoursSpecification', dayOfWeek: SCHEMA_DIA[d.dia], opens: t.abre, closes: t.cierra })),
    )
  if (n.otras_webs.length) nodo.sameAs = n.otras_webs
  return {
    '@context': 'https://schema.org',
    '@graph': [nodo, { '@type': 'WebSite', '@id': `${url}#web`, url, name: n.nombre, alternateName: n.marca }],
  }
}

/** Reglas de medida confirmadas de los cubrerradiadores, por clave de modelo. */
export function reglasCubrerradiador(
  modelos: { clave: string; suma_cm: { ancho: number | null; alto: number | null; fondo: number | null }; confirmado: boolean }[],
  soloConfirmadas = true,
) {
  return Object.fromEntries(modelos.filter((m) => !soloConfirmadas || m.confirmado).map((m) => [m.clave, m.suma_cm]))
}
