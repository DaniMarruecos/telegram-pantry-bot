// Formularios de presupuesto: lo común a todos (recorridos.md §1, comun.md §4).
// - Construye el pedido con la forma de recorridos.md §8 y lo valida con el módulo compartido del back
//   (src/lib/pedido): mismo esquema, misma referencia y mismos textos de WhatsApp que el servidor.
// - Con servidor: POST /api/presupuesto (multipart, reto ALTCHA resuelto en el navegador).
// - Sin servidor (demo estática o HTML de un solo fichero): abre WhatsApp con el texto listo o el email.
// - Visibilidad condicional con data-si, borrador en el navegador, adjuntos con sus límites y «Recibido».
import {
  ERRORES,
  asuntoEmail,
  calcularMueble,
  crearReferencia,
  csvPiezas,
  enlaceEmail,
  enlaceWhatsApp,
  lineasPedido,
  textoWhatsApp,
  validarPedido,
  type Adjunto,
  type DatosPedido,
  type ErroresCampo,
  type PedidoParaTexto,
} from '../lib/pedido'

type Producto = 'encimera' | 'corte' | 'cubrerradiador' | 'general'
type Canal = 'whatsapp' | 'web'

const EMAIL_MEGA = 'megasl@megasl.com'
const MAX_ARCHIVOS = 5
const MAX_BYTES = 20 * 1024 * 1024
const EXT_FOTO = ['jpg', 'jpeg', 'png', 'webp', 'heic', 'heif', 'gif', 'pdf']
const EXT_CORTE = [...EXT_FOTO, 'xlsx', 'xls', 'csv', 'txt']

// --- Textos aprobados (comun.md §4.6 y cada página). Sustituyen a los mensajes genéricos del esquema. ---
const CLAVE_ERROR: Record<string, keyof typeof ERRORES> = Object.fromEntries(
  Object.entries(ERRORES).map(([k, v]) => [v, k as keyof typeof ERRORES]),
)
const NADA_QUE_CORTAR = 'Sube el archivo, apunta una pieza o añade una foto del dibujo, y con eso empezamos.'
const TEXTO_ERROR: Partial<Record<keyof typeof ERRORES, string>> = {
  nombre: '¿Cómo te llamas? Es para saber por quién preguntar cuando te contestemos.',
  contacto: 'Déjanos un teléfono o un email para mandarte el precio.',
  telefono: 'A este teléfono le faltan cifras. Revísalo.',
  telefonoLlamada: 'Déjanos el teléfono para poder llamarte.',
  email: 'A este email le falta algo. Revisa la @ y lo que va detrás.',
  codigoPostal: 'Pon tu código postal, 5 cifras como 28038: es para saber si llegamos hasta tu casa.',
  largo: 'Pon el largo de un tramo o añade una foto, y con eso empezamos.',
  medidaRadiador: 'Pon las tres medidas del radiador o añade una foto, y con eso empezamos.',
  archivo: NADA_QUE_CORTAR,
  pieza: NADA_QUE_CORTAR,
  idea: NADA_QUE_CORTAR,
  consulta: 'Cuéntanos en una frase qué necesitas, o añade una foto.',
}
const ERRORES_ADJUNTOS = {
  tipo: 'Este archivo no lo podemos abrir. Mándalo como foto, PDF o Excel.',
  muchos: 'Caben 5 archivos. Si tienes más, mándanos el resto por WhatsApp.',
  pesan: 'Entre todos pasan de 20 MB. Quita alguno o mándalo por WhatsApp.',
}
const MENSAJE_FALLO_WEB =
  'No ha salido, y no es culpa tuya. Lo que has escrito sigue aquí: prueba otra vez, mándalo por WhatsApp o llámanos al 915 510 262.'

function textoError(ruta: string, mensaje: string): string {
  if (ruta === 'datos.entrada') return '¿Cómo tienes el despiece? Elige una de las tres opciones.'
  if (/^datos\.tramos_cm\.\d+$/.test(ruta) && mensaje === ERRORES.medida)
    return '¿Seguro? Las medidas van en centímetros: 240, no 2400.'
  const clave = CLAVE_ERROR[mensaje]
  return (clave && TEXTO_ERROR[clave]) || mensaje
}

// --- Utilidades ---------------------------------------------------------------------------------

const leer = (k: string) => {
  try {
    return localStorage.getItem(k)
  } catch {
    return null
  }
}
const guardar = (k: string, v: string | null) => {
  try {
    if (v === null) localStorage.removeItem(k)
    else localStorage.setItem(k, v)
  } catch {
    /* sin almacenamiento: el formulario funciona igual, sin borrador */
  }
}
/** Visible dentro de su formulario (el formulario entero puede estar escondido en /presupuesto/). */
const visible = (el: Element) => {
  const h = el.closest('[hidden]')
  return !h || h.matches('form')
}
const tamano = (b: number) => (b >= 1024 * 1024 ? `${(b / 1024 / 1024).toFixed(1).replace('.', ',')} MB` : `${Math.max(1, Math.round(b / 1024))} KB`)
const numeroDemo = () => {
  const f = (window as unknown as { megaDemoWa?: () => string }).megaDemoWa
  return typeof f === 'function' ? f() : ''
}
const evento = (nombre: string, datos: Record<string, unknown>) =>
  window.dispatchEvent(new CustomEvent('mega:evento', { detail: { nombre, ...datos } }))

/** Parámetros de la página. En el HTML de un solo fichero (demo) los pone su enrutador en window.__megaQuery. */
export const consultaActual = () => (window as unknown as { __megaQuery?: string }).__megaQuery ?? location.search

// --- Servidor y antispam ------------------------------------------------------------------------
// Se comprueba al primer toque en un formulario (no al cargar: así una web sin servidor no deja errores).

type EstadoServidor = 'desconocido' | 'si' | 'no'
let estadoServidor: EstadoServidor = /^https?:$/.test(location.protocol) ? 'desconocido' : 'no'
let comprobacion: Promise<EstadoServidor> | null = null
let reto: Promise<string | null> | null = null

async function resolverReto(): Promise<string | null> {
  try {
    const r = await fetch('/api/altcha', { cache: 'no-store', headers: { Accept: 'application/json' } })
    if (!r.ok || !(r.headers.get('content-type') ?? '').includes('json')) return null
    const challenge = await r.json()
    const [{ solveChallenge }, { deriveKey }] = await Promise.all([import('altcha-lib'), import('altcha-lib/algorithms/web/pbkdf2')])
    const solution = await solveChallenge({ challenge, deriveKey })
    return solution ? btoa(JSON.stringify({ challenge, solution })) : null
  } catch {
    return null
  }
}

function comprobarServidor(): Promise<EstadoServidor> {
  if (estadoServidor !== 'desconocido') return Promise.resolve(estadoServidor)
  if (!comprobacion) {
    reto = resolverReto()
    comprobacion = reto.then((carga) => (estadoServidor = carga ? 'si' : 'no'))
  }
  return comprobacion
}

function nuevoReto(): Promise<string | null> {
  reto = resolverReto()
  return reto
}

interface RespuestaServidor {
  estado: number
  cuerpo: {
    ok?: boolean
    ref?: string
    resumen?: string[]
    mensaje?: string
    campos?: ErroresCampo
    whatsapp?: { texto: string; enlace: string | null }
  }
}

async function enviarAlServidor(entrada: unknown, archivos: File[], trampa: string): Promise<RespuestaServidor | null> {
  for (let intento = 0; intento < 2; intento++) {
    const carga = intento === 0 ? await (reto ?? nuevoReto()) : await nuevoReto()
    if (!carga) return null
    const fd = new FormData()
    fd.append('pedido', JSON.stringify(entrada))
    fd.append('altcha', carga)
    fd.append('web_empresa', trampa)
    for (const f of archivos) fd.append('adjuntos', f, f.name)
    try {
      const r = await fetch('/api/presupuesto', { method: 'POST', body: fd, headers: { Accept: 'application/json' } })
      const cuerpo = await r.json().catch(() => ({}))
      reto = null // cada reto vale para un envío
      if (r.status === 400 && cuerpo.error === 'antispam' && intento === 0) continue
      nuevoReto() // deja otro preparado por si hay que reenviar
      return { estado: r.status, cuerpo }
    } catch {
      return null
    }
  }
  return null
}

// --- Visibilidad condicional --------------------------------------------------------------------
// data-si="campo=v1,v2;otro=v3": se ve si TODAS las condiciones se cumplen. «_» = nada elegido.

function valores(form: HTMLFormElement, nombre: string): string[] {
  // Los campos de cada pieza (canto, veta…) se leen aparte, en piezas().
  const els = [...form.querySelectorAll<HTMLInputElement>(`[name="${nombre}"]`)].filter((el) => !el.closest('.pieza'))
  return els
    .filter((el) => ((el.type === 'radio' || el.type === 'checkbox') ? el.checked : el.value.trim() !== '') && visible(el))
    .map((el) => (el.type === 'checkbox' && el.value === 'on' ? 'on' : el.value))
}

function aplicarCondiciones(form: HTMLFormElement) {
  // Dos pasadas: una condición puede depender de un campo que otra condición acaba de esconder.
  for (let i = 0; i < 2; i++) {
    form.querySelectorAll<HTMLElement>('[data-si]').forEach((el) => {
      const cumple = el.dataset.si!.split(';').every((cond) => {
        const [campo, lista] = cond.split('=')
        const permitidos = lista.split(',')
        const v = valores(form, campo)
        return v.length === 0 ? permitidos.includes('_') : v.some((x) => permitidos.includes(x))
      })
      el.hidden = !cumple
    })
  }
}

// --- Lectura de campos --------------------------------------------------------------------------

const uno = (form: HTMLFormElement, n: string) => valores(form, n)[0]
const texto = (form: HTMLFormElement, n: string) => {
  const el = form.querySelector<HTMLInputElement | HTMLTextAreaElement>(`[name="${n}"]`)
  return el && visible(el) ? el.value.trim() : ''
}

function contactoComun(form: HTMLFormElement) {
  const c: Record<string, unknown> = { nombre: texto(form, 'nombre') }
  const mixto = texto(form, 'contacto')
  if (mixto) {
    if (mixto.includes('@')) c.email = mixto
    else c.telefono = mixto
  }
  if (texto(form, 'telefono')) c.telefono = texto(form, 'telefono')
  if (texto(form, 'email')) c.email = texto(form, 'email')
  const cp = texto(form, 'codigo_postal')
  if (cp) c.codigo_postal = cp
  c.profesional = valores(form, 'profesional').includes('on')
  const empresa = texto(form, 'empresa')
  if (empresa) c.empresa = empresa
  return c
}

function tramos(form: HTMLFormElement): string[] {
  return ['tramo1', 'tramo2', 'tramo3', 'tramo_isla'].map((n) => texto(form, n)).filter(Boolean)
}

interface Pieza { uds: string; largo_mm: string; ancho_mm: string; canto: string; veta?: string; fila: HTMLElement }

function piezas(form: HTMLFormElement): Pieza[] {
  return [...form.querySelectorAll<HTMLElement>('.pieza')]
    .map((fila) => {
      const v = (n: string) => (fila.querySelector<HTMLInputElement>(`[name="${n}"]`)?.value ?? '').trim()
      return { uds: v('uds'), largo_mm: v('largo'), ancho_mm: v('ancho'), canto: v('canto') || 'ninguno', veta: v('veta') || undefined, fila }
    })
    .filter((p) => p.largo_mm || p.ancho_mm)
}

const datosPorProducto: Record<Producto, (form: HTMLFormElement) => Record<string, unknown>> = {
  encimera(form) {
    const huecos = valores(form, 'huecos')
    return {
      uso: uno(form, 'uso'),
      material: uno(form, 'material') ?? 'aconsejadme',
      especie: uno(form, 'especie') ?? null,
      forma: uno(form, 'forma') ?? 'recta',
      tramos_cm: tramos(form),
      fondo_cm: texto(form, 'fondo') || undefined,
      grosor: uno(form, 'grosor') ?? 'aconsejadme',
      huecos: huecos.length ? huecos : ['no_lo_se'],
      entrega: uno(form, 'entrega') ?? 'no_lo_se',
    }
  },
  corte(form) {
    const entrada = uno(form, 'entrada')
    const para = uno(form, 'para_cuando') === 'fecha' && texto(form, 'fecha') ? texto(form, 'fecha') : 'sin_prisa'
    return {
      entrada,
      tablero: uno(form, 'tablero'),
      grosor: uno(form, 'grosor'),
      decorado: texto(form, 'decorado') || undefined,
      canto: uno(form, 'canto'),
      mecanizado: valores(form, 'mecanizado'),
      mecanizado_otro: texto(form, 'mecanizado_otro') || undefined,
      para_cuando: para,
      entrega: uno(form, 'entrega') ?? 'recoger',
      piezas: entrada === 'piezas' ? piezas(form).map(({ fila: _f, ...p }) => p) : [],
      idea: texto(form, 'idea') || undefined,
    }
  },
  cubrerradiador(form) {
    const reglas = JSON.parse(form.dataset.reglas ?? '{}') as Record<string, { suma: { ancho: number | null; alto: number | null; fondo: number | null } }>
    const modelo = uno(form, 'modelo') ?? 'aconsejadme'
    const radiador = { ancho: texto(form, 'ancho') || undefined, alto: texto(form, 'alto') || undefined, fondo: texto(form, 'fondo') || undefined }
    const n = (s?: string) => (s ? Number(s.replace(',', '.')) : undefined)
    const mueble = calcularMueble({ ancho: n(radiador.ancho), alto: n(radiador.alto), fondo: n(radiador.fondo) }, reglas[modelo]?.suma)
    return {
      modelo,
      radiador_cm: radiador,
      mueble_cm: mueble,
      acabado: uno(form, 'acabado') ?? 'aconsejadme',
      rodapie: uno(form, 'rodapie') ?? 'no_lo_se',
      instalado: (uno(form, 'instalado') ?? 'si') === 'si',
    }
  },
  general(form) {
    if (form.dataset.variante === 'llamada') {
      const tema = uno(form, 'tema')
      return { texto: `Quiero que me llaméis${tema ? `. Tema: ${tema}` : ''}.` }
    }
    return { texto: texto(form, 'texto') || undefined }
  },
}

function construirEntrada(form: HTMLFormElement, canal: Canal) {
  const producto = form.dataset.pedido as Producto
  const contacto = contactoComun(form)
  if (producto === 'general') {
    const franja = uno(form, 'franja')
    contacto.franja = franja && franja !== 'igual' ? franja : null
    contacto.prefiere = form.dataset.variante === 'llamada' ? 'llamada' : uno(form, 'prefiere')
  } else if (canal === 'whatsapp') contacto.prefiere = 'whatsapp'
  return {
    producto,
    origen: form.dataset.origen,
    canal,
    contacto,
    comentario: texto(form, 'comentario') || undefined,
    datos: datosPorProducto[producto](form),
  }
}

// --- Errores en el sitio ------------------------------------------------------------------------

function limpiarErrores(form: HTMLFormElement) {
  form.querySelectorAll<HTMLElement>('[data-error], [data-error-pieza]').forEach((e) => {
    e.hidden = true
    e.textContent = ''
  })
  form.querySelectorAll('[aria-invalid]').forEach((e) => e.removeAttribute('aria-invalid'))
  const m = form.querySelector<HTMLElement>('.mensaje-envio')
  if (m) m.hidden = true
}

function mostrarErrores(form: HTMLFormElement, campos: ErroresCampo) {
  let primero: HTMLElement | null = null
  const contenedores = [...form.querySelectorAll<HTMLElement>('[data-error]')]
  const filas = piezas(form)
  for (const [ruta, mensaje] of Object.entries(campos)) {
    const pz = ruta.match(/^datos\.piezas\.(\d+)\.(\w+)/)
    if (pz && filas[Number(pz[1])]) {
      const fila = filas[Number(pz[1])].fila
      const e = fila.querySelector<HTMLElement>('[data-error-pieza]')!
      e.textContent = pz[2] === 'uds' ? 'Pon cuántas piezas quieres de esta medida.' : 'A esta pieza le falta el largo o el ancho, o no es un número.'
      e.hidden = false
      const campo = fila.querySelector<HTMLElement>(pz[2] === 'uds' ? '[name="uds"]' : pz[2] === 'largo_mm' ? '[name="largo"]' : '[name="ancho"]')
      campo?.setAttribute('aria-invalid', 'true')
      primero ??= campo
      continue
    }
    const destino = contenedores.find((c) => visible(c.parentElement!) && c.dataset.error!.split(' ').includes(ruta))
      ?? contenedores.find((c) => visible(c.parentElement!) && c.dataset.error!.split(' ').some((r) => ruta.startsWith(r + '.')))
    if (!destino || !destino.hidden) continue
    destino.innerHTML = '<svg class="ico" aria-hidden="true"><use href="#i-aviso"/></svg>'
    destino.append(document.createTextNode(textoError(ruta, mensaje)))
    destino.hidden = false
    const campo = destino.closest('.campo, fieldset')?.querySelector<HTMLElement>('input:not([type="hidden"]), textarea, select')
    if (campo && campo.type !== 'radio' && campo.type !== 'checkbox' && campo.type !== 'file') campo.setAttribute('aria-invalid', 'true')
    primero ??= campo ?? destino
  }
  if (!primero) {
    // Un error sin sitio propio: se dice junto a los botones.
    const m = form.querySelector<HTMLElement>('.mensaje-envio')!
    m.textContent = Object.entries(campos).map(([r, t]) => textoError(r, t)).join(' ')
    m.hidden = false
    primero = m
  }
  primero.focus({ preventScroll: false })
  evento('error_validacion', { producto: form.dataset.pedido, campos: Object.keys(campos) })
}

// --- Cada formulario ----------------------------------------------------------------------------

function iniciar(form: HTMLFormElement) {
  const producto = form.dataset.pedido as Producto
  const p = form.dataset.p!
  const claveBorrador = `mega-borrador-${p}`
  const recibido = document.getElementById(`${p}-recibido`) as HTMLElement
  let archivos: File[] = []
  let ultimoTexto = ''
  let ultimoPedido: PedidoParaTexto | null = null

  // Piezas del despiece (corte)
  const cajaPiezas = form.querySelector<HTMLElement>('[data-piezas]')
  const plantilla = form.querySelector<HTMLTemplateElement>('[data-plantilla-pieza]')
  let nFila = 0
  function anadirPieza(valores?: Partial<Record<string, string>>) {
    if (!cajaPiezas || !plantilla) return
    const fila = plantilla.content.firstElementChild!.cloneNode(true) as HTMLElement
    nFila++
    fila.setAttribute('aria-label', `Pieza ${cajaPiezas.children.length + 1}`)
    fila.querySelectorAll<HTMLElement>('.campo').forEach((c) => {
      const campo = c.querySelector<HTMLInputElement>('input, select')!
      campo.id = `${p}-pz${nFila}-${campo.name}`
      c.querySelector('label')!.htmlFor = campo.id
      if (valores?.[campo.name] !== undefined) campo.value = valores[campo.name]!
    })
    cajaPiezas.append(fila)
    return fila
  }
  form.querySelector('[data-anadir-pieza]')?.addEventListener('click', () => {
    const fila = anadirPieza()
    fila?.querySelector<HTMLInputElement>('[name="largo"]')?.focus()
  })
  cajaPiezas?.addEventListener('click', (e) => {
    const b = (e.target as HTMLElement).closest('[data-quitar-pieza]')
    if (!b) return
    b.closest('.pieza')!.remove()
    if (!cajaPiezas.children.length) anadirPieza()
    cajaPiezas.querySelectorAll('.pieza').forEach((f, i) => f.setAttribute('aria-label', `Pieza ${i + 1}`))
    alCambiar()
  })

  // Borrador: se guarda al escribir y se recupera al volver (por ejemplo, después de ir a WhatsApp).
  function guardarBorrador() {
    const d: Record<string, unknown> = {}
    form.querySelectorAll<HTMLInputElement>('input, textarea, select').forEach((el) => {
      if (!el.name || el.type === 'file' || el.name === 'web_empresa' || el.closest('.pieza')) return
      if (el.type === 'radio' || el.type === 'checkbox') {
        const lista = (d[el.name] as string[]) ?? []
        if (el.checked) lista.push(el.value)
        d[el.name] = lista
      } else d[el.name] = el.value
    })
    if (cajaPiezas) d.__piezas = [...cajaPiezas.querySelectorAll('.pieza')].map((f) =>
      Object.fromEntries([...f.querySelectorAll<HTMLInputElement>('input, select')].map((c) => [c.name, c.value])))
    guardar(claveBorrador, JSON.stringify(d))
  }
  function aplicarValores(d: Record<string, unknown>) {
    for (const [k, v] of Object.entries(d)) {
      if (k === '__piezas') continue
      form.querySelectorAll<HTMLInputElement>(`[name="${k}"]`).forEach((el) => {
        if (el.type === 'radio' || el.type === 'checkbox') el.checked = Array.isArray(v) ? v.includes(el.value) : v === el.value || (v === '1' && el.value === 'on')
        else if (typeof v === 'string' && el.type !== 'file') el.value = v
      })
    }
    if (cajaPiezas && Array.isArray(d.__piezas) && d.__piezas.length) {
      cajaPiezas.replaceChildren()
      for (const pz of d.__piezas as Record<string, string>[]) anadirPieza(pz)
    }
  }
  try {
    const b = leer(claveBorrador)
    if (b) aplicarValores(JSON.parse(b))
  } catch {
    /* borrador roto: se ignora */
  }
  if (cajaPiezas && !cajaPiezas.children.length) anadirPieza()
  // Llega sabiendo de dónde vienes: ?uso=lavadora&material=compacto (recorridos.md §1.2).
  const q = new URLSearchParams(consultaActual())
  const delEnlace: Record<string, string> = {}
  q.forEach((v, k) => {
    if (k !== 'producto' && form.querySelector(`[name="${CSS.escape(k)}"]`)) delEnlace[k] = v
  })
  aplicarValores(delEnlace)

  // Casillas que se excluyen («Ninguno» y «No lo sé» frente a «Placa» y «Fregadero»).
  form.addEventListener('change', (e) => {
    const el = e.target as HTMLInputElement
    if (el.type !== 'checkbox' || !el.checked) return
    const grupo = form.querySelectorAll<HTMLInputElement>(`input[type="checkbox"][name="${el.name}"]`)
    grupo.forEach((o) => {
      if (o === el) return
      if (el.hasAttribute('data-exclusiva') || o.hasAttribute('data-exclusiva')) o.checked = false
    })
  })

  // Cotas del plano (encimera): la cota de cada tramo se marca cuando tiene medida.
  function cotas() {
    form.querySelectorAll<HTMLInputElement>('[data-tramo]').forEach((inp) => {
      form.querySelectorAll(`[data-cota="${inp.dataset.tramo}"]`).forEach((g) => g.classList.toggle('llena', inp.value.trim() !== ''))
    })
  }

  // Corte: cuenta de tableros y avisos por pieza.
  const configTablero = form.dataset.tablero ? JSON.parse(form.dataset.tablero) : null
  function cuentaTableros() {
    const salida = form.querySelector<HTMLElement>('[data-cuenta]')
    if (!salida || !configTablero) return
    const lista = piezas(form)
    const num = (s: string) => Number(s.replace(',', '.'))
    const { largo, ancho, saneadoMm, sierraMm, precios } = configTablero
    const L = largo - 2 * saneadoMm
    const A = ancho - 2 * saneadoMm
    const items: { name: string; width: number; height: number }[] = []
    let metrosCanto = 0
    let validas = true
    for (const pz of lista) {
      const l = num(pz.largo_mm), a = num(pz.ancho_mm), u = Math.round(num(pz.uds || '1'))
      const aviso = pz.fila.querySelector<HTMLElement>('[data-aviso-pieza]')!
      aviso.hidden = true
      if (!(l > 0 && a > 0 && u > 0)) { validas = false; continue }
      if ((l > L || a > A) && (a > L || l > A)) {
        aviso.textContent = `Esta pieza no sale de un tablero de ${largo} × ${ancho} mm. Revisa la medida o cuéntanos en «¿Algo más?» cómo la quieres.`
        aviso.hidden = false
        validas = false
        continue
      }
      if (l < 50 || a < 50) {
        aviso.textContent = '¿Seguro? Son menos de 5 cm. Las medidas van en milímetros: 720, no 72.'
        aviso.hidden = false
      }
      for (let k = 0; k < Math.min(u, 500); k++) items.push({ name: String(items.length), width: l, height: a })
      const lados = { ninguno: 0, '1_largo': l, '2_largos': 2 * l, todo: 2 * (l + a), otro: 0 }[pz.canto] ?? 0
      metrosCanto += (lados * u) / 1000
    }
    const total = lista.reduce((s, x) => s + (Math.round(num(x.uds || '1')) || 0), 0)
    const muchas = form.querySelector<HTMLElement>('[data-muchas]')
    if (muchas) muchas.hidden = lista.length <= 25
    const GP = (window as unknown as { GP?: { packer: (a: unknown, b: unknown) => unknown[] } }).GP
    if (!items.length) { salida.textContent = ''; return }
    let tableros: number | null = null
    if (GP) {
      try {
        const rotar = !lista.some((x) => x.veta)
        tableros = GP.packer({ binWidth: L, binHeight: A, items }, { kerfSize: sierraMm, allowRotation: rotar }).length
      } catch { tableros = null }
    }
    salida.textContent = tableros
      ? `${total} ${total === 1 ? 'pieza' : 'piezas'}. Con estas piezas salen ${tableros} ${tableros === 1 ? 'tablero' : 'tableros'} de ${largo} × ${ancho} mm.`
      : `${total} ${total === 1 ? 'pieza' : 'piezas'}.`
    // Orientativo (solo en «Ver lo pendiente de confirmar»): melamina blanca y canto PVC con la tarifa publicada.
    const orient = form.querySelector<HTMLElement>('[data-orientativo-texto]')
    const grosor = uno(form, 'grosor')
    const decorado = texto(form, 'decorado').toLowerCase()
    if (orient && tableros && validas && uno(form, 'tablero') === 'melamina' && grosor && precios.blanca[grosor] && (!decorado || decorado.includes('blanc'))) {
      const precioTableros = tableros * precios.blanca[grosor]
      const precioCanto = metrosCanto * precios.cantoMetro
      const eur = (n: number) => n.toLocaleString('es-ES', { minimumFractionDigits: 2, maximumFractionDigits: 2 })
      orient.textContent = `Tablero y canto: unos ${eur(precioTableros + precioCanto)} € con IVA (${tableros} × ${eur(precios.blanca[grosor])} € de melamina blanca de ${grosor} mm y ${eur(metrosCanto)} m de canto PVC), con la tarifa del ${precios.fecha}. Sin cortes especiales ni mecanizado; el precio cerrado te lo damos nosotros.`
    } else if (orient) orient.textContent = 'apunta piezas de melamina blanca de 10, 16 o 19 mm para calcularlo.'
  }

  // Cubrerradiador: medida del mueble con la regla del modelo, y avisos de medidas raras.
  function medidaMueble() {
    const salida = form.querySelector<HTMLElement>('[data-mueble]')
    if (!salida) return
    const reglas = JSON.parse(form.dataset.reglas ?? '{}') as Record<string, { nombre: string; suma: Record<'ancho' | 'alto' | 'fondo', number | null> }>
    const modelo = uno(form, 'modelo') ?? 'aconsejadme'
    const r = reglas[modelo]
    const m = (k: string) => Number(texto(form, k).replace(',', '.')) || 0
    const med = { ancho: m('ancho'), alto: m('alto'), fondo: m('fondo') }
    const avisos: Record<string, string> = {}
    if (med.ancho > 300) avisos.ancho = '¿Seguro? Son más de 3 metros. Las medidas van en centímetros.'
    if (med.alto > 300) avisos.alto = '¿Seguro? Son más de 3 metros. Las medidas van en centímetros.'
    if (med.fondo > 50) avisos.fondo = '¿Seguro? Un radiador no suele salir tanto de la pared. Revisa el fondo.'
    form.querySelectorAll<HTMLElement>('[data-aviso]').forEach((a) => {
      a.textContent = avisos[a.dataset.aviso!] ?? ''
      a.hidden = !avisos[a.dataset.aviso!]
    })
    if (!r || !med.ancho || !med.alto || !med.fondo) { salida.textContent = ''; return }
    const s = r.suma
    if (s.ancho != null && s.alto != null && s.fondo != null) {
      salida.textContent = `Tu ${r.nombre}: ${med.ancho + s.ancho} × ${med.alto + s.alto} × ${med.fondo + s.fondo} cm. La medida final te la confirmamos con el precio.`
    } else {
      const partes = (['ancho', 'alto', 'fondo'] as const).filter((k) => s[k] != null).map((k) => `${k} ${med[k] + (s[k] as number)} cm`)
      salida.textContent = partes.length
        ? `Tu ${r.nombre}: ${partes.join(', ')}. El resto lo calculamos nosotros con tus medidas.`
        : `Para el ${r.nombre} la suma la hacemos nosotros con las medidas de tu radiador.`
    }
  }

  let empezado = false
  let temporizador: number | undefined
  function alCambiar() {
    aplicarCondiciones(form)
    cotas()
    cuentaTableros()
    medidaMueble()
    clearTimeout(temporizador)
    temporizador = window.setTimeout(guardarBorrador, 300)
  }
  form.addEventListener('input', alCambiar)
  form.addEventListener('change', alCambiar)
  const alEmpezar = () => {
    if (empezado) return
    empezado = true
    evento('formulario_empezado', { producto })
    comprobarServidor()
  }
  form.addEventListener('focusin', alEmpezar)
  form.addEventListener('pointerdown', alEmpezar)
  // El script de las piezas llega aparte (guillotine-packer): se recuenta cuando esté.
  window.addEventListener('load', cuentaTableros)
  alCambiar()

  // Adjuntos
  const caja = form.querySelector<HTMLElement>('[data-adjuntos]')
  const inputArchivos = caja?.querySelector<HTMLInputElement>('input[type="file"]')
  const listaArchivos = caja?.querySelector<HTMLUListElement>('.lista-adjuntos')
  const errorArchivos = caja?.querySelector<HTMLElement>('[data-error="adjuntos"]')
  const extensiones = producto === 'corte' ? EXT_CORTE : EXT_FOTO
  function pintarArchivos() {
    if (!listaArchivos) return
    listaArchivos.replaceChildren(
      ...archivos.map((f, i) => {
        const li = document.createElement('li')
        const s = document.createElement('span')
        s.textContent = `${f.name} · ${tamano(f.size)}`
        const b = document.createElement('button')
        b.type = 'button'
        b.className = 'boton-texto'
        b.textContent = 'Quitar'
        b.setAttribute('aria-label', `Quitar ${f.name}`)
        b.addEventListener('click', () => {
          archivos.splice(i, 1)
          pintarArchivos()
          inputArchivos?.focus()
        })
        li.append(s, b)
        return li
      }),
    )
  }
  inputArchivos?.addEventListener('change', () => {
    const nuevos = [...(inputArchivos.files ?? [])]
    let error = ''
    for (const f of nuevos) {
      const ext = (f.name.split('.').pop() ?? '').toLowerCase()
      if (!extensiones.includes(ext) && !f.type.startsWith('image/')) { error = ERRORES_ADJUNTOS.tipo; continue }
      if (archivos.length >= MAX_ARCHIVOS) { error = ERRORES_ADJUNTOS.muchos; break }
      if (archivos.reduce((s, x) => s + x.size, 0) + f.size > MAX_BYTES) { error = ERRORES_ADJUNTOS.pesan; continue }
      archivos.push(f)
      evento('adjunto_añadido', { producto })
    }
    inputArchivos.value = ''
    pintarArchivos()
    if (errorArchivos) {
      errorArchivos.textContent = error
      errorArchivos.hidden = !error
    }
    if (archivos.length) form.querySelectorAll<HTMLElement>('[data-error]').forEach((e) => {
      if (/tramos_cm|radiador_cm|datos\.texto|datos\.idea|datos\.piezas/.test(e.dataset.error!)) e.hidden = true
    })
  })

  // Copiar el texto
  async function copiar(textoACopiar: string, salida: HTMLElement | null) {
    try {
      await navigator.clipboard.writeText(textoACopiar)
      if (salida) salida.textContent = 'Copiado. Pégalo en un mensaje o en un email.'
    } catch {
      if (salida) salida.textContent = 'No se ha podido copiar solo: selecciona el texto de arriba y cópialo.'
    }
  }

  function prepararPedido(canal: Canal): { entrada: ReturnType<typeof construirEntrada>; pedido: PedidoParaTexto } | null {
    limpiarErrores(form)
    const entrada = construirEntrada(form, canal)
    const r = validarPedido(entrada, { adjuntos: archivos.length })
    if (!r.ok) {
      mostrarErrores(form, r.campos)
      return null
    }
    const adjuntos: Adjunto[] = archivos.map((f) => ({ nombre: f.name, tipo: f.type || 'application/octet-stream', bytes: f.size }))
    return { entrada, pedido: { ...r.pedido, ref: crearReferencia(r.pedido.producto), adjuntos } }
  }

  form.querySelector('[data-copiar]')?.addEventListener('click', () => {
    const listo = prepararPedido('whatsapp')
    if (!listo) return
    copiar(textoWhatsApp(listo.pedido), form.querySelector('[data-copiado]'))
  })

  form.querySelector('[data-borrar]')?.addEventListener('click', () => {
    form.reset()
    archivos = []
    pintarArchivos()
    if (cajaPiezas) {
      cajaPiezas.replaceChildren()
      anadirPieza()
    }
    guardar(claveBorrador, null)
    limpiarErrores(form)
    alCambiar()
    guardar(claveBorrador, null)
  })

  function mostrarRecibido(modo: 'whatsapp' | 'web' | 'email', pedido: PedidoParaTexto, textoMensaje: string, enlaceWa: string, resumen?: string[]) {
    ultimoTexto = textoMensaje
    ultimoPedido = pedido
    const q = (k: string) => recibido.querySelector<HTMLElement>(`[data-r="${k}"]`)!
    const nombre = pedido.contacto.nombre
    const llamada = form.dataset.variante === 'llamada'
    q('titulo').textContent =
      modo === 'whatsapp' ? `Se ha abierto WhatsApp con tu pedido ${pedido.ref}.` : modo === 'email' ? `Se ha abierto tu email con el pedido ${pedido.ref}.` : `Recibido, ${nombre}.`
    q('ref').textContent = llamada && modo === 'web'
      ? `Te llamamos ${pedido.contacto.franja === 'manana' ? 'por la mañana' : pedido.contacto.franja === 'tarde' ? 'por la tarde' : ''} al ${pedido.contacto.telefono ?? ''}. Tu referencia es ${pedido.ref}.`.replace('  ', ' ')
      : `Tu pedido es el ${pedido.ref}. Si nos llamas o nos escribes, dinos ese número y lo encontramos enseguida.`
    q('whatsapp').hidden = modo !== 'whatsapp'
    if (modo === 'email') {
      q('whatsapp').hidden = false
      q('whatsapp').textContent = 'Pulsa enviar en tu programa de correo para que nos llegue. Las fotos, añádelas ahí o mándalas por WhatsApp.'
    }
    q('resumen').textContent = (resumen ?? lineasPedido(pedido)).join('\n')
    q('noabre').hidden = modo !== 'whatsapp'
    const descargar = q('descargar')
    descargar.hidden = !csvPiezas(pedido)
    q('copiado').textContent = ''
    let abrir = recibido.querySelector<HTMLAnchorElement>('[data-r="abrir"]')
    if (modo === 'whatsapp') {
      if (!abrir) {
        abrir = document.createElement('a')
        abrir.dataset.r = 'abrir'
        abrir.className = 'boton'
        abrir.target = '_blank'
        abrir.rel = 'noopener'
        abrir.textContent = 'Abrir WhatsApp otra vez'
        q('copiar').before(abrir)
      }
      abrir.href = enlaceWa
      abrir.hidden = false
    } else if (abrir) abrir.hidden = true
    form.hidden = true
    recibido.hidden = false
    recibido.focus()
    guardar(claveBorrador, null)
  }
  recibido.querySelector('[data-r="copiar"]')?.addEventListener('click', () => copiar(ultimoTexto, recibido.querySelector('[data-r="copiado"]')))
  recibido.querySelector('[data-r="descargar"]')?.addEventListener('click', () => {
    if (!ultimoPedido) return
    const csv = csvPiezas(ultimoPedido)
    if (!csv) return
    const a = document.createElement('a')
    a.href = URL.createObjectURL(new Blob([csv], { type: 'text/csv;charset=utf-8' }))
    a.download = `${ultimoPedido.ref}-despiece.csv`
    a.click()
    setTimeout(() => URL.revokeObjectURL(a.href), 1000)
  })
  recibido.querySelector('[data-r="volver"]')?.addEventListener('click', () => {
    recibido.hidden = true
    form.hidden = false
    form.querySelector<HTMLButtonElement>('[data-borrar]')?.click()
    form.querySelector<HTMLElement>('input:not([type="hidden"]), textarea')?.focus()
  })

  function abrirWhatsApp(ventana: Window | null, enlace: string) {
    if (ventana && !ventana.closed) {
      ventana.location.href = enlace
      return
    }
    // Sin «noopener» en las opciones: con él, window.open devuelve null aunque abra la pestaña.
    const w = window.open(enlace, '_blank')
    if (w) w.opener = null
    else location.href = enlace
  }

  const avisoEnvio = (texto: string) => {
    const m = form.querySelector<HTMLElement>('.mensaje-envio')!
    m.textContent = texto
    m.hidden = false
    m.focus()
  }

  form.addEventListener('submit', async (e) => {
    e.preventDefault()
    const boton = (e as SubmitEvent).submitter as HTMLButtonElement | null
    const canal = (boton?.dataset.canal as Canal) ?? 'whatsapp'
    const listo = prepararPedido(canal)
    if (!listo) return
    const { entrada, pedido } = listo
    const trampa = (form.querySelector<HTMLInputElement>('[name="web_empresa"]')?.value ?? '')
    const telefonoWa = numeroDemo()

    if (canal === 'whatsapp') {
      // La ventana se abre ya, dentro del toque: si después hay que esperar al servidor, no la bloquea el navegador.
      const ventana = estadoServidor === 'no' ? null : window.open('', '_blank')
      let textoFinal = textoWhatsApp(pedido)
      let ref = pedido.ref
      if ((await comprobarServidor()) === 'si') {
        boton?.setAttribute('aria-busy', 'true')
        const r = await enviarAlServidor(entrada, archivos, trampa)
        boton?.removeAttribute('aria-busy')
        if (r?.estado === 422 && r.cuerpo.campos) {
          ventana?.close()
          mostrarErrores(form, r.cuerpo.campos)
          return
        }
        if (r?.cuerpo.whatsapp?.texto) textoFinal = r.cuerpo.whatsapp.texto
        if (r?.cuerpo.ref) ref = r.cuerpo.ref
        if (!r || r.estado >= 500) evento('envio_fallido', { producto, estado: r?.estado ?? 0 })
      }
      const enlace = enlaceWhatsApp(telefonoWa, textoFinal)
      abrirWhatsApp(ventana, enlace)
      evento('enviado_whatsapp', { producto })
      mostrarRecibido('whatsapp', { ...pedido, ref }, textoFinal, enlace)
      return
    }

    // Por la web
    if ((await comprobarServidor()) === 'si') {
      boton?.setAttribute('aria-busy', 'true')
      boton && (boton.disabled = true)
      const r = await enviarAlServidor(entrada, archivos, trampa)
      boton?.removeAttribute('aria-busy')
      boton && (boton.disabled = false)
      if (r?.estado === 201 && r.cuerpo.ref) {
        evento('enviado_web', { producto })
        const final = { ...pedido, ref: r.cuerpo.ref }
        mostrarRecibido('web', final, r.cuerpo.whatsapp?.texto ?? textoWhatsApp(final), enlaceWhatsApp(telefonoWa, textoWhatsApp(final)), r.cuerpo.resumen)
        return
      }
      if (r?.estado === 422 && r.cuerpo.campos) {
        mostrarErrores(form, r.cuerpo.campos)
        return
      }
      evento('envio_fallido', { producto, estado: r?.estado ?? 0 })
      avisoEnvio(r?.cuerpo.mensaje ?? MENSAJE_FALLO_WEB)
      return
    }
    // Sin servidor (demo): se abre el email del cliente con el texto; los adjuntos no viajan.
    const cuerpo = textoWhatsApp(pedido)
    const a = document.createElement('a')
    a.href = enlaceEmail(EMAIL_MEGA, asuntoEmail(pedido), cuerpo)
    a.click()
    evento('enviado_web', { producto, demo: true })
    mostrarRecibido('email', pedido, cuerpo, enlaceWhatsApp(telefonoWa, cuerpo))
  })
}

document.querySelectorAll<HTMLFormElement>('form[data-pedido]').forEach(iniciar)

export type { DatosPedido }
