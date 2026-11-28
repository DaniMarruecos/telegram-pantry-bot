// Lógica de POST /api/presupuesto, sin nada de Astro para poder probarla con Request/Response
// estándar. El endpoint (src/pages/api/presupuesto.ts) solo junta las dependencias y la llama.
//
// Qué recibe: multipart/form-data con
//   pedido      → JSON con la forma de recorridos.md §8 (sin ref, fecha ni adjuntos: los pone el servidor)
//   adjuntos    → 0 a 5 archivos (fotos, PDF; en corte también Excel, CSV, texto)
//   altcha      → solución del widget ALTCHA
//   web_empresa → campo trampa (vacío)
// o application/json con { pedido, altcha, web_empresa } si no hay archivos.
//
// Qué responde (siempre JSON, sin caché):
//   201 { ok: true, ref, fecha, producto, resumen[], whatsapp: { texto, enlace }, acuse }
//   400 antispam / adjuntos · 413 demasiado grande · 422 validación con `campos` · 429 límite
//   503 envío por web apagado (el front pasa a WhatsApp) · 502 fallo al enviar (lleva el texto de WhatsApp)
import { validarPedido, type Pedido } from '../pedido/esquema'
import {
  calcularMueble,
  csvPiezas,
  emailAcuse,
  emailNegocio,
  enlaceWhatsApp,
  lineasPedido,
  textoWhatsApp,
  type DatosNegocio,
} from '../pedido/mensajes'
import { crearReferencia, fechaMadridISO } from '../pedido/referencia'
import { LIMITES, revisarAdjuntos, type ArchivoAceptado } from './adjuntos'
import { CAMPO_ALTCHA, CAMPO_TRAMPA, comprobarAltcha, esRobot, type LimiteEnvios } from './antispam'
import type { ConfigBack } from './config'
import type { AdjuntoCorreo, TransporteCorreo } from './correo'

export interface NegocioServidor extends DatosNegocio {
  /** Número de WhatsApp de MEGA. null mientras no esté confirmado (recorridos.md §11). */
  whatsapp: string | null
}

export interface Dependencias {
  config: ConfigBack
  transporte: TransporteCorreo | null
  /** Intentos (cualquier POST) y envíos reales, por IP. */
  limiteIntentos: LimiteEnvios
  limiteEnvios: LimiteEnvios
  negocio: NegocioServidor
  /** Regla de medida de cada modelo de cubrerradiador (colección «cubrerradiadores»). */
  reglasCubre?: Record<string, { ancho?: number | null; alto?: number | null; fondo?: number | null } | undefined>
  /** Copia de los adjuntos en disco (solo si ADJUNTOS_DIR está puesto). */
  guardar?: (ref: string, archivos: ArchivoAceptado[]) => Promise<void>
  ahora?: () => Date
  registro?: (evento: string, datos?: Record<string, unknown>) => void
}

/** Margen para los campos de texto y la codificación multipart. */
export const BYTES_PETICION = LIMITES.bytesTotal + 1024 * 1024

const json = (estado: number, cuerpo: unknown, extra: Record<string, string> = {}) =>
  new Response(JSON.stringify(cuerpo), {
    status: estado,
    headers: { 'Content-Type': 'application/json; charset=utf-8', 'Cache-Control': 'no-store', ...extra },
  })

const MENSAJES = {
  noDisponible: (tel: string) =>
    `Ahora no podemos recibir pedidos por la web. Mándanoslo por WhatsApp o llámanos al ${tel}.`,
  grande: 'Los archivos pesan más de 20 MB entre todos. Manda fotos más pequeñas o menos archivos.',
  limite: (tel: string) => `Has mandado varios pedidos seguidos. Espera un poco o llámanos al ${tel}.`,
  formato: 'No hemos podido leer el formulario. Recarga la página y vuelve a probar.',
  antispam: 'No hemos podido comprobar el envío. Pulsa otra vez en enviar.',
  validacion: 'Revisa los datos marcados y vuelve a enviar.',
  envio: (tel: string) => `No hemos podido enviar tu pedido. Mándalo por WhatsApp o llámanos al ${tel}.`,
}

interface Lectura {
  pedido: unknown
  altcha: string | null
  trampa: unknown
  archivos: File[]
}

async function leerPeticion(request: Request): Promise<Lectura | null> {
  const tipo = request.headers.get('content-type') ?? ''
  try {
    if (tipo.includes('multipart/form-data')) {
      const f = await request.formData()
      const crudo = f.get('pedido')
      return {
        pedido: typeof crudo === 'string' ? JSON.parse(crudo) : null,
        altcha: (f.get(CAMPO_ALTCHA) as string | null) ?? null,
        trampa: f.get(CAMPO_TRAMPA),
        archivos: f.getAll('adjuntos').filter((x): x is File => typeof x !== 'string'),
      }
    }
    if (tipo.includes('application/json')) {
      const b = (await request.json()) as Record<string, unknown>
      return {
        pedido: b.pedido,
        altcha: typeof b[CAMPO_ALTCHA] === 'string' ? (b[CAMPO_ALTCHA] as string) : null,
        trampa: b[CAMPO_TRAMPA],
        archivos: [],
      }
    }
  } catch {
    return null
  }
  return null
}

export async function manejarPresupuesto(request: Request, ip: string, deps: Dependencias): Promise<Response> {
  const { config, negocio } = deps
  const registro = deps.registro ?? (() => {})
  const ahora = deps.ahora?.() ?? new Date()

  if (request.method !== 'POST') return json(405, { ok: false, error: 'metodo' }, { Allow: 'POST' })

  if (!deps.transporte || config.faltan.length > 0 || !config.altchaClave || !config.destino || !config.remitente) {
    registro('presupuesto.no_configurado', { faltan: config.faltan })
    return json(503, { ok: false, error: 'no_disponible', mensaje: MENSAJES.noDisponible(negocio.telefono) })
  }

  const largo = Number(request.headers.get('content-length') ?? '0')
  if (largo > BYTES_PETICION) return json(413, { ok: false, error: 'demasiado_grande', mensaje: MENSAJES.grande })

  const intento = deps.limiteIntentos.intentar(ip, ahora.getTime())
  if (!intento.ok)
    return json(429, { ok: false, error: 'limite', mensaje: MENSAJES.limite(negocio.telefono) }, { 'Retry-After': String(intento.esperaSegundos) })

  const lectura = await leerPeticion(request)
  if (!lectura) return json(400, { ok: false, error: 'formato', mensaje: MENSAJES.formato })

  // Robot: se le contesta como si todo fuera bien y no se envía nada.
  if (esRobot(lectura.trampa)) {
    registro('presupuesto.trampa')
    return json(201, { ok: true, ref: crearReferencia('general', ahora), fecha: fechaMadridISO(ahora) })
  }

  const altcha = await comprobarAltcha(lectura.altcha, config.altchaClave)
  if (!altcha.ok) {
    registro('presupuesto.altcha', { motivo: altcha.motivo })
    return json(400, { ok: false, error: 'antispam', motivo: altcha.motivo, mensaje: MENSAJES.antispam })
  }

  const producto = (lectura.pedido as { producto?: unknown } | null)?.producto
  const adj = await revisarAdjuntos(lectura.archivos, typeof producto === 'string' ? producto : '')
  if (!adj.ok)
    return json(422, { ok: false, error: 'validacion', mensaje: MENSAJES.validacion, campos: { adjuntos: adj.error } })

  const v = validarPedido(lectura.pedido, { adjuntos: adj.archivos.length })
  if (!v.ok) return json(422, { ok: false, error: 'validacion', mensaje: MENSAJES.validacion, campos: v.campos })

  const envio = deps.limiteEnvios.intentar(ip, ahora.getTime())
  if (!envio.ok)
    return json(429, { ok: false, error: 'limite', mensaje: MENSAJES.limite(negocio.telefono) }, { 'Retry-After': String(envio.esperaSegundos) })

  const datos = v.pedido
  if (datos.producto === 'cubrerradiador') {
    const m = calcularMueble(datos.datos.radiador_cm, deps.reglasCubre?.[datos.datos.modelo])
    if (m) datos.datos.mueble_cm = m
  }
  const pedido: Pedido = {
    ...datos,
    ref: crearReferencia(datos.producto, ahora),
    fecha: fechaMadridISO(ahora),
    adjuntos: adj.archivos.map((a) => ({ nombre: a.nombre, tipo: a.tipo, bytes: a.bytes })),
  }

  const opciones = { adjuntosEnPedido: true, negocio }
  const correo = emailNegocio(pedido, opciones)
  const adjuntosCorreo: AdjuntoCorreo[] = adj.archivos.map((a) => ({ nombre: a.nombre, tipo: a.tipo, contenido: a.contenido }))
  const csv = csvPiezas(pedido)
  if (csv) adjuntosCorreo.push({ nombre: `${pedido.ref}-despiece.csv`, tipo: 'text/csv', contenido: new TextEncoder().encode(csv) })

  const whatsappTexto = textoWhatsApp(pedido, opciones)
  const whatsapp = { texto: whatsappTexto, enlace: negocio.whatsapp ? enlaceWhatsApp(negocio.whatsapp, whatsappTexto) : null }

  try {
    await deps.transporte.enviar({
      de: config.remitente,
      para: config.destino,
      responderA: correo.responderA,
      asunto: correo.asunto,
      texto: correo.texto,
      html: correo.html,
      adjuntos: adjuntosCorreo,
    })
  } catch (e) {
    registro('presupuesto.envio_fallido', { ref: pedido.ref, transporte: deps.transporte.nombre, error: e instanceof Error ? e.message : 'desconocido' })
    return json(502, { ok: false, error: 'envio', mensaje: MENSAJES.envio(negocio.telefono), ref: pedido.ref, whatsapp })
  }

  let acuse = false
  if (config.acuse && pedido.contacto.email) {
    const a = emailAcuse(pedido, opciones)
    try {
      await deps.transporte.enviar({ de: config.remitente, para: pedido.contacto.email, asunto: a.asunto, texto: a.texto, html: a.html })
      acuse = true
    } catch (e) {
      registro('presupuesto.acuse_fallido', { ref: pedido.ref, error: e instanceof Error ? e.message : 'desconocido' })
    }
  }

  if (deps.guardar && adj.archivos.length) {
    try {
      await deps.guardar(pedido.ref, adj.archivos)
    } catch (e) {
      registro('presupuesto.guardar_fallido', { ref: pedido.ref, error: e instanceof Error ? e.message : 'desconocido' })
    }
  }

  // Sin datos personales en el registro: solo referencia, producto y canal.
  registro('presupuesto.enviado', { ref: pedido.ref, producto: pedido.producto, canal: pedido.canal, adjuntos: pedido.adjuntos.length })
  return json(201, {
    ok: true,
    ref: pedido.ref,
    fecha: pedido.fecha,
    producto: pedido.producto,
    resumen: lineasPedido(pedido),
    whatsapp,
    acuse,
  })
}
