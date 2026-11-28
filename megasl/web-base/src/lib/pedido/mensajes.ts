// Una sola función para todos los textos del pedido: WhatsApp, email a MEGA, acuse al cliente y CSV
// del despiece (recorridos.md §2–§4, §7 y §8: «el texto de WhatsApp y el del email salen de una única
// función que recibe este objeto, para que los dos digan lo mismo»).
// Sin dependencias de Node: el front lo reutiliza en el plan B de la demo (sin servidor).
// Las frases fijas están juntas en TEXTOS para que el redactor las retoque sin tocar la lógica.
import type { Adjunto, DatosPedido, Pieza } from './esquema'
import {
  ACABADOS_CUBRE,
  CANTOS_CORTE,
  CANTOS_PIEZA,
  ENTRADAS_CORTE,
  ENTREGAS_CORTE,
  ENTREGAS_ENCIMERA,
  ESPECIES,
  FORMAS,
  GROSORES_CORTE,
  HUECOS,
  MATERIALES_ENCIMERA,
  MECANIZADOS,
  MODELOS_CUBRE,
  TABLEROS,
  USOS,
} from './opciones'

export const TEXTOS = {
  saludo: (nombre: string) => `Hola, soy ${nombre}.`,
  cabecera: {
    encimera: 'Os pido precio de una encimera',
    corte: 'Os paso un despiece para cortar',
    cubrerradiador: 'Os pido precio de un cubrerradiador',
    general: 'Os hago una consulta',
  },
  nombreProducto: {
    encimera: 'encimera',
    corte: 'despiece',
    cubrerradiador: 'cubrerradiador',
    general: 'consulta',
  },
  asuntoProducto: { encimera: 'Encimera', corte: 'Corte', cubrerradiador: 'Cubrerradiador', general: 'Consulta' },
  fotoDemo: (n: number) => (n > 1 ? `Fotos o archivos: os los mando ahora por aquí` : 'Foto: os la mando ahora por aquí'),
  fotoServidor: (n: number, ref: string) =>
    n > 1 ? `Fotos o archivos (${n}): van con el pedido ${ref}` : `Foto: va con el pedido ${ref}`,
  profesional: 'Soy profesional',
  enviadoDesde: (sitio: string) => `Enviado desde ${sitio}`,
  respuesta: (nombre: string, negocio: string, producto: string, ref: string) =>
    `Hola ${nombre}, te escribimos de ${negocio} por tu ${producto} ${ref}`,
  acuse: {
    asunto: (ref: string, negocio: string) => `Tu pedido ${ref} en ${negocio}`,
    hola: (nombre: string) => `Hola ${nombre}:`,
    recibido: (ref: string) => `Hemos recibido tu petición de precio. Tu referencia es ${ref}.`,
    loQueNosMandas: 'Lo que nos has mandado:',
    ahora: (plazo: string) => `Qué pasa ahora: lo mira el taller y te contestamos con el precio ${plazo}.`,
    prisa: (telefono: string) => `Si tienes prisa, llámanos al ${telefono} y dinos tu referencia.`,
  },
} as const

export interface DatosNegocio {
  nombre: string
  telefono: string
  direccion: string
  /** Texto del horario ya formateado (sale de la colección de contenidos «negocio»). */
  horario?: string
  /** Plazo de respuesta `[confirmar]`. Sin dato: «en horario de tienda» (recorridos.md §11). */
  plazoRespuesta?: string
  sitio?: string
}

/** Datos verificados de negocio.md. El servidor los sustituye por los de la colección «negocio». */
export const NEGOCIO_POR_DEFECTO: DatosNegocio = {
  nombre: 'Maderas Eugenio García',
  telefono: '915 510 262',
  direccion: 'Calle Mendívil 24, 28038 Madrid',
  sitio: 'megasl.com',
}

/** Lo que necesitan los textos: el pedido validado más su referencia y sus adjuntos. */
export type PedidoParaTexto = DatosPedido & { ref: string; adjuntos?: Adjunto[]; fecha?: string }

export interface OpcionesTexto {
  /** true cuando el pedido se guardó en el servidor y los archivos van en el email. */
  adjuntosEnPedido?: boolean
  negocio?: DatosNegocio
}

// --- Utilidades ---------------------------------------------------------------------------------

const fmt = new Intl.NumberFormat('es-ES', { maximumFractionDigits: 1, useGrouping: false })
export const num = (n: number | undefined | null) => (n === undefined || n === null ? '' : fmt.format(n))

function lista(xs: string[]): string {
  if (xs.length <= 1) return xs.join('')
  return `${xs.slice(0, -1).join(', ')} y ${xs[xs.length - 1]}`
}

const mayuscula = (s: string) => (s ? s[0].toUpperCase() + s.slice(1) : s)

/** «https://www.megasl.com/encimeras/» → «megasl.com/encimeras». */
export function sitioDesdeOrigen(origen: string | undefined, sitio = 'megasl.com'): string {
  if (!origen) return sitio
  try {
    const u = new URL(origen)
    const ruta = u.pathname.replace(/\/+$/, '')
    return `${u.hostname.replace(/^www\./, '')}${ruta}`
  } catch {
    return sitio
  }
}

/** Teléfono español a formato internacional sin «+» (para wa.me y tel:). */
export function telefonoInternacional(telefono: string): string {
  let d = telefono.trim()
  const tieneMas = d.startsWith('+')
  d = d.replace(/\D/g, '')
  if (!tieneMas && d.startsWith('00')) d = d.slice(2)
  else if (!tieneMas && d.length === 9) d = `34${d}`
  return d
}

export function enlaceWhatsApp(telefono: string, texto: string): string {
  return `https://wa.me/${telefonoInternacional(telefono)}?text=${encodeURIComponent(texto)}`
}

export function enlaceTelefono(telefono: string): string {
  return `tel:+${telefonoInternacional(telefono)}`
}

/** Para «Enviar por la web» en la demo sin servidor (mailto, sin adjuntos). */
export function enlaceEmail(destino: string, asunto: string, cuerpo: string): string {
  return `mailto:${destino}?subject=${encodeURIComponent(asunto)}&body=${encodeURIComponent(cuerpo)}`
}

function fechaLegible(iso: string | undefined): string {
  const f = iso ? new Date(iso) : new Date()
  return new Intl.DateTimeFormat('es-ES', {
    timeZone: 'Europe/Madrid',
    day: '2-digit',
    month: '2-digit',
    year: 'numeric',
    hour: '2-digit',
    minute: '2-digit',
  }).format(f)
}

function tamano(bytes: number): string {
  if (bytes >= 1024 * 1024) return `${num(Math.round((bytes / 1024 / 1024) * 10) / 10)} MB`
  return `${Math.max(1, Math.round(bytes / 1024))} KB`
}

// --- Líneas del pedido, producto a producto ----------------------------------------------------

function piezaTexto(pz: Pieza): string {
  const canto = pz.canto === 'otro' && pz.canto_otro ? `canto ${pz.canto_otro}` : CANTOS_PIEZA[pz.canto].texto
  let s = `- ${pz.uds} x ${num(pz.largo_mm)} x ${num(pz.ancho_mm)}, ${canto}`
  if (pz.veta) s += `, veta a lo ${pz.veta === 'largo' ? 'largo' : 'ancho'}`
  return s
}

function lineasEncimera(p: Extract<DatosPedido, { producto: 'encimera' }>): string[] {
  const d = p.datos
  const l: string[] = []
  const material =
    d.material === 'maciza' && d.especie
      ? `${MATERIALES_ENCIMERA.maciza} de ${ESPECIES[d.especie]}`
      : MATERIALES_ENCIMERA[d.material]
  const esCocina = d.uso === 'cocina'
  const tramos = d.tramos_cm.filter((t) => t > 0)
  const fondo = d.fondo_cm ? `Fondo: ${num(d.fondo_cm)} cm` : ''

  if (d.uso) l.push(`- Para: ${USOS[d.uso]}`)
  l.push(`- Material: ${material}`)
  if (esCocina) {
    const partes: string[] = [FORMAS[d.forma].texto]
    if (tramos.length === 1) partes.push(`Largo: ${num(tramos[0])} cm`)
    else tramos.forEach((t, i) => partes.push(`Tramo ${i + 1}: ${num(t)} cm`))
    if (tramos.length === 0) partes.push('Medidas: en la foto')
    if (fondo) partes.push(fondo)
    l.push(`- Forma: ${partes.join('. ')}`)
  } else {
    const medidas = tramos.length ? tramos.map((t) => num(t)).join(' + ') : ''
    if (medidas || d.fondo_cm)
      l.push(`- Medidas: ${[medidas && `${medidas} cm de largo`, d.fondo_cm && `${num(d.fondo_cm)} cm de fondo`].filter(Boolean).join(', ')}`)
    else l.push('- Medidas: en la foto')
  }
  const grosor = d.grosor === 'aconsejadme' ? 'el que me aconsejéis' : d.grosor
  if (esCocina || d.grosor !== 'aconsejadme') l.push(`- Grosor: ${grosor}`)
  if (esCocina) l.push(`- Huecos: ${lista(d.huecos.map((h) => HUECOS[h]))}`)
  if (d.solo_corte) l.push('- Ya tengo la encimera: solo hay que cortarla')
  if (esCocina || d.entrega !== 'no_lo_se') {
    const cp = p.contacto.codigo_postal && d.entrega !== 'recoger' ? ` (${p.contacto.codigo_postal})` : ''
    l.push(`- La quiero: ${ENTREGAS_ENCIMERA[d.entrega]}${cp}`)
  }
  return l
}

function lineasCorte(p: Extract<DatosPedido, { producto: 'corte' }>): string[] {
  const d = p.datos
  const l: string[] = []
  if (d.entrada === 'archivo') l.push('Os mando el despiece en archivo.')
  if (d.entrada === 'idea') {
    if (d.idea) l.push(`Mi idea: ${d.idea}`)
    l.push('Os mando el boceto.')
  }
  const tablero: string[] = []
  if (d.tablero && d.tablero !== 'en_archivo') tablero.push(TABLEROS[d.tablero])
  if (d.decorado) tablero.push(d.decorado)
  if (d.grosor && d.grosor !== 'en_archivo') tablero.push(GROSORES_CORTE[d.grosor])
  const frases: string[] = []
  if (tablero.length) frases.push(`Tablero: ${tablero.join(' ')}.`)
  if (d.canto && d.canto !== 'en_archivo') frases.push(`Canto: ${CANTOS_CORTE[d.canto]}.`)
  if (frases.length) l.push(frases.join(' '))
  if (d.entrada === 'piezas' && d.piezas.length) {
    l.push('Piezas (uds x largo x ancho en mm):')
    for (const pz of d.piezas) l.push(piezaTexto(pz))
  }
  if (d.mecanizado.length || d.mecanizado_otro) {
    const m: string[] = d.mecanizado.filter((x) => x !== 'otro').map((x) => MECANIZADOS[x])
    if (!d.mecanizado_otro && d.mecanizado.includes('otro')) m.push('otro, os lo explico')
    // El detalle va pegado a la lista: «bisagras en las 2 puertas».
    l.push(`Mecanizado: ${[lista(m), d.mecanizado_otro].filter(Boolean).join(' ')}`)
  }
  if (d.tablero_propio) l.push('El tablero lo traigo yo.')
  const cp = d.entrega === 'llevar' && p.contacto.codigo_postal ? ` (${p.contacto.codigo_postal})` : ''
  const cuando =
    d.para_cuando === 'sin_prisa' ? 'Sin prisa.' : `Para el ${d.para_cuando.split('-').reverse().join('/')}.`
  l.push(`${mayuscula(ENTREGAS_CORTE[d.entrega])}${cp}. ${cuando}`)
  return l
}

/** Medida del mueble a partir del radiador y la regla del modelo (+cm). null si la regla no es completa. */
export function calcularMueble(
  radiador: { ancho?: number; alto?: number; fondo?: number },
  suma: { ancho?: number | null; alto?: number | null; fondo?: number | null } | undefined,
): { ancho: number; alto: number; fondo: number } | null {
  if (!suma || !radiador.ancho || !radiador.alto || !radiador.fondo) return null
  if (suma.ancho == null || suma.alto == null || suma.fondo == null) return null
  return { ancho: radiador.ancho + suma.ancho, alto: radiador.alto + suma.alto, fondo: radiador.fondo + suma.fondo }
}

function lineasCubrerradiador(p: Extract<DatosPedido, { producto: 'cubrerradiador' }>): string[] {
  const d = p.datos
  const l: string[] = []
  let acabado: string = ACABADOS_CUBRE[d.acabado]
  if (d.acabado === 'madera' && d.color_madera) acabado += ` ${d.color_madera}`
  l.push(`- Modelo: ${MODELOS_CUBRE[d.modelo]}, ${acabado}`)
  const r = d.radiador_cm
  if (r.ancho && r.alto && r.fondo) {
    const m = d.mueble_cm
    const mueble =
      m && m.ancho && m.alto && m.fondo ? ` (mueble: ${num(m.ancho)} x ${num(m.alto)} x ${num(m.fondo)} cm)` : ''
    l.push(`- Radiador: ${num(r.ancho)} x ${num(r.alto)} x ${num(r.fondo)} cm${mueble}`)
  } else if (r.ancho || r.alto || r.fondo) {
    const partes = [r.ancho && `ancho ${num(r.ancho)}`, r.alto && `alto ${num(r.alto)}`, r.fondo && `fondo ${num(r.fondo)}`]
    l.push(`- Radiador: ${partes.filter(Boolean).join(', ')} cm; el resto, en la foto`)
  } else l.push('- Radiador: medidas en la foto')
  if (d.rodapie === 'si') l.push('- Hay rodapié')
  if (d.rodapie === 'no') l.push('- No hay rodapié')
  l.push(d.instalado ? `- Instalado en ${p.contacto.codigo_postal ?? '(código postal sin poner)'}` : '- Lo recojo en Mendívil 24')
  return l
}

function lineasGeneral(p: Extract<DatosPedido, { producto: 'general' }>): string[] {
  const l: string[] = []
  if (p.datos.texto) l.push(p.datos.texto)
  const c = p.contacto
  if (c.prefiere === 'llamada' || c.franja) {
    const franja = c.franja === 'manana' ? ' por la mañana' : c.franja === 'tarde' ? ' por la tarde' : ''
    l.push(`- Llamadme${franja}${c.telefono ? ` al ${c.telefono}` : ''}`)
  }
  return l
}

/** Las líneas de detalle, en el orden en que el taller las usa. */
export function lineasPedido(p: DatosPedido): string[] {
  switch (p.producto) {
    case 'encimera':
      return lineasEncimera(p)
    case 'corte':
      return lineasCorte(p)
    case 'cubrerradiador':
      return lineasCubrerradiador(p)
    case 'general':
      return lineasGeneral(p)
  }
}

function lineaAdjuntos(p: PedidoParaTexto, o: OpcionesTexto): string | null {
  const n = p.adjuntos?.length ?? 0
  if (n === 0) return null
  const t = o.adjuntosEnPedido ? TEXTOS.fotoServidor(n, p.ref) : TEXTOS.fotoDemo(n)
  return p.producto === 'corte' ? t : `- ${t}`
}

function lineasFinales(p: PedidoParaTexto): string[] {
  const l: string[] = []
  if (p.comentario) l.push(p.producto === 'corte' ? `Además: ${p.comentario}` : `- Además: ${p.comentario}`)
  if (p.contacto.profesional)
    l.push(`${TEXTOS.profesional}${p.contacto.empresa ? ` (${p.contacto.empresa})` : ''}.`)
  return l
}

// --- WhatsApp -----------------------------------------------------------------------------------

/** Texto que el cliente manda a MEGA por WhatsApp (recorridos.md §2–§4). */
export function textoWhatsApp(p: PedidoParaTexto, o: OpcionesTexto = {}): string {
  const negocio = o.negocio ?? NEGOCIO_POR_DEFECTO
  const l = [`${TEXTOS.saludo(p.contacto.nombre)} ${TEXTOS.cabecera[p.producto]} (ref. ${p.ref}).`]
  l.push(...lineasPedido(p))
  const adj = lineaAdjuntos(p, o)
  if (adj) l.push(adj)
  l.push(...lineasFinales(p))
  l.push(TEXTOS.enviadoDesde(sitioDesdeOrigen(p.origen, negocio.sitio)))
  return l.join('\n')
}

/** Saludo con el que MEGA contesta al cliente desde el email («Responder por WhatsApp»). */
export function textoRespuesta(p: PedidoParaTexto, o: OpcionesTexto = {}): string {
  const negocio = o.negocio ?? NEGOCIO_POR_DEFECTO
  return TEXTOS.respuesta(p.contacto.nombre, negocio.nombre, TEXTOS.nombreProducto[p.producto], p.ref)
}

// --- Email a MEGA -------------------------------------------------------------------------------

/** «Encimera | compacto | en L 240 + 120 cm | Laura | ENC-2811-7Q4» */
export function asuntoEmail(p: PedidoParaTexto): string {
  const partes: string[] = [TEXTOS.asuntoProducto[p.producto]]
  if (p.producto === 'encimera') {
    const d = p.datos
    partes.push(d.material === 'aconsejadme' ? 'material sin elegir' : MATERIALES_ENCIMERA[d.material])
    const tramos = d.tramos_cm.filter((t) => t > 0).map((t) => num(t))
    const forma = d.uso === 'cocina' ? FORMAS[d.forma].texto : d.uso ? USOS[d.uso] : ''
    partes.push([forma, tramos.length ? `${tramos.join(' + ')} cm` : 'medidas en foto'].filter(Boolean).join(' '))
  } else if (p.producto === 'corte') {
    const d = p.datos
    const tablero = [
      d.tablero && d.tablero !== 'en_archivo' ? TABLEROS[d.tablero] : '',
      d.decorado ?? '',
      d.grosor && d.grosor !== 'en_archivo' && d.grosor !== 'otro' ? d.grosor : '',
    ]
      .filter(Boolean)
      .join(' ')
    partes.push(tablero || ENTRADAS_CORTE[d.entrada])
    if (d.entrada === 'piezas') {
      const total = d.piezas.reduce((s, pz) => s + pz.uds, 0)
      partes.push(`${total} ${total === 1 ? 'pieza' : 'piezas'}`)
    } else partes.push(d.entrada === 'archivo' ? 'archivo adjunto' : 'idea con boceto')
  } else if (p.producto === 'cubrerradiador') {
    const d = p.datos
    partes.push(MODELOS_CUBRE[d.modelo])
    const r = d.radiador_cm
    partes.push(r.ancho && r.alto && r.fondo ? `${num(r.ancho)} x ${num(r.alto)} x ${num(r.fondo)} cm` : 'medidas en foto')
  } else {
    const t = p.datos.texto ?? 'con foto'
    partes.push(t.length > 40 ? `${t.slice(0, 40).trimEnd()}…` : t)
  }
  partes.push(p.contacto.nombre, p.ref)
  return partes.join(' | ').replace(/[\r\n]+/g, ' ')
}

export interface Email {
  asunto: string
  texto: string
  html: string
  /** Email del cliente para «Responder a», si lo dio. */
  responderA?: string
}

const esc = (s: string) =>
  s.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;').replace(/'/g, '&#39;')

function contactoLineas(p: PedidoParaTexto, o: OpcionesTexto): { etiqueta: string; valor: string; enlace?: string }[] {
  const c = p.contacto
  const r: { etiqueta: string; valor: string; enlace?: string }[] = []
  r.push({ etiqueta: 'Nombre', valor: `${c.nombre}${c.profesional ? ` (profesional${c.empresa ? `, ${c.empresa}` : ''})` : ''}` })
  if (c.telefono) {
    r.push({ etiqueta: 'Llamar', valor: c.telefono, enlace: enlaceTelefono(c.telefono) })
    r.push({
      etiqueta: 'Responder por WhatsApp',
      valor: 'abrir el chat con el saludo escrito',
      enlace: enlaceWhatsApp(c.telefono, textoRespuesta(p, o)),
    })
  }
  if (c.email) r.push({ etiqueta: 'Email', valor: c.email, enlace: `mailto:${c.email}` })
  if (c.prefiere) r.push({ etiqueta: 'Prefiere', valor: c.prefiere === 'llamada' ? 'que le llaméis' : c.prefiere })
  if (c.franja) r.push({ etiqueta: 'Franja', valor: c.franja === 'manana' ? 'mañana' : 'tarde' })
  if (c.codigo_postal) r.push({ etiqueta: 'Código postal', valor: c.codigo_postal })
  return r
}

/** Email que recibe MEGA: mismas líneas que WhatsApp, contacto pulsable, adjuntos y origen. */
export function emailNegocio(p: PedidoParaTexto, o: OpcionesTexto = {}): Email {
  const asunto = asuntoEmail(p)
  const detalle = lineasPedido(p)
  const finales = lineasFinales(p)
  const contacto = contactoLineas(p, o)
  const canal = p.canal === 'whatsapp' ? 'por WhatsApp (copia guardada en la web)' : 'por la web'
  const cabecera = `Pedido ${p.ref} · ${TEXTOS.nombreProducto[p.producto]} · ${fechaLegible(p.fecha)} · ${canal}`
  const adjuntos = (p.adjuntos ?? []).map((a) => `${a.nombre} (${tamano(a.bytes)})`)
  const origen = p.origen ?? 'sin página de origen'

  const texto = [
    cabecera,
    '',
    ...detalle,
    ...finales,
    '',
    'Contacto',
    ...contacto.map((c) => `${c.etiqueta}: ${c.valor}${c.enlace && !c.enlace.startsWith('mailto:') ? ` → ${c.enlace}` : ''}`),
    '',
    `Adjuntos: ${adjuntos.length ? adjuntos.join(', ') : 'ninguno'}`,
    `Página: ${origen}`,
  ].join('\n')

  const html = `<!doctype html><html lang="es"><body style="font-family:system-ui,sans-serif;font-size:16px;line-height:1.5;color:#1d1d1b;max-width:640px">
<p style="color:#555;font-size:14px">${esc(cabecera)}</p>
<p>${[...detalle, ...finales].map(esc).join('<br>')}</p>
<h2 style="font-size:17px;margin:24px 0 8px">Contacto</h2>
<p>${contacto
    .map((c) =>
      c.enlace
        ? `<a href="${esc(c.enlace)}" style="display:inline-block;margin:0 8px 8px 0;padding:10px 14px;border:1px solid #1d1d1b;border-radius:6px;color:#1d1d1b;text-decoration:none"><strong>${esc(c.etiqueta)}</strong>: ${esc(c.valor)}</a>`
        : `<strong>${esc(c.etiqueta)}</strong>: ${esc(c.valor)}<br>`,
    )
    .join('\n')}</p>
<p><strong>Adjuntos</strong>: ${adjuntos.length ? adjuntos.map(esc).join(', ') : 'ninguno'}<br>
<strong>Página</strong>: ${esc(origen)}</p>
</body></html>`

  return { asunto, texto, html, responderA: p.contacto.email }
}

// --- Acuse al cliente ---------------------------------------------------------------------------

export function emailAcuse(p: PedidoParaTexto, o: OpcionesTexto = {}): Email {
  const negocio = o.negocio ?? NEGOCIO_POR_DEFECTO
  const a = TEXTOS.acuse
  const detalle = [...lineasPedido(p), ...lineasFinales(p)]
  const n = p.adjuntos?.length ?? 0
  if (n) detalle.push(`- ${n === 1 ? '1 archivo adjunto' : `${n} archivos adjuntos`}`)
  const pie = [negocio.nombre, negocio.direccion, negocio.horario ? `Horario: ${negocio.horario}` : '', `Teléfono: ${negocio.telefono}`].filter(Boolean)
  const parrafos = [
    a.hola(p.contacto.nombre),
    a.recibido(p.ref),
    [a.loQueNosMandas, ...detalle].join('\n'),
    a.ahora(negocio.plazoRespuesta ?? 'en horario de tienda'),
    a.prisa(negocio.telefono),
    pie.join('\n'),
  ]
  const texto = parrafos.join('\n\n')
  const html = `<!doctype html><html lang="es"><body style="font-family:system-ui,sans-serif;font-size:16px;line-height:1.5;color:#1d1d1b;max-width:640px">
${parrafos.map((par) => `<p>${par.split('\n').map(esc).join('<br>')}</p>`).join('\n')}
</body></html>`
  return { asunto: a.asunto(p.ref, negocio.nombre), texto, html }
}

// --- CSV del despiece ---------------------------------------------------------------------------

/** Columnas de la plantilla (investigacion/competencia.md §5.2). */
export const COLUMNAS_CSV = [
  'Ref',
  'Uds',
  'Largo (mm)',
  'Ancho (mm)',
  'Grosor (mm)',
  'Material/decorado',
  'Veta (L/A/—)',
  'Canto L1',
  'Canto L2',
  'Canto A1',
  'Canto A2',
  'Mecanizado/observaciones',
]

const celda = (v: string) => (/[;"\n\r]/.test(v) ? `"${v.replace(/"/g, '""')}"` : v)

/**
 * Despiece en CSV para el optimizador del taller y para «Descargar mi despiece»: separador «;»,
 * coma decimal y BOM, como lo abre el Excel español. null si el pedido no trae piezas.
 */
export function csvPiezas(p: DatosPedido): string | null {
  if (p.producto !== 'corte' || p.datos.piezas.length === 0) return null
  const d = p.datos
  const material = [d.tablero && d.tablero !== 'en_archivo' ? TABLEROS[d.tablero] : '', d.decorado ?? ''].filter(Boolean).join(' ')
  const grosor = d.grosor && /^\d+$/.test(d.grosor) ? d.grosor : ''
  const canto = d.canto && d.canto !== 'sin' && d.canto !== 'en_archivo' ? CANTOS_CORTE[d.canto] : 'Sí'
  const filas = d.piezas.map((pz, i) => {
    const lados: readonly string[] = CANTOS_PIEZA[pz.canto].lados
    const obs = [pz.canto === 'otro' ? `Canto: ${pz.canto_otro ?? 'especial'}` : ''].filter(Boolean).join('. ')
    return [
      String(i + 1),
      String(pz.uds),
      num(pz.largo_mm),
      num(pz.ancho_mm),
      grosor,
      material,
      pz.veta === 'largo' ? 'L' : pz.veta === 'ancho' ? 'A' : '—',
      ...['L1', 'L2', 'A1', 'A2'].map((lado) => (lados.includes(lado) ? canto : '')),
      obs,
    ]
      .map(celda)
      .join(';')
  })
  return '﻿' + [COLUMNAS_CSV.join(';'), ...filas].join('\r\n') + '\r\n'
}
