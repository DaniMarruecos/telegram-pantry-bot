import { describe, expect, it } from 'vitest'
import { ERRORES, validarPedido } from '../src/lib/pedido/esquema'
import { consulta, cortePablo, cubreMarta, encimeraLaura } from './ayudas'

const copia = <T>(o: T): T => JSON.parse(JSON.stringify(o))

describe('esquema del pedido', () => {
  it('acepta los cuatro pedidos de ejemplo de recorridos.md', () => {
    for (const p of [encimeraLaura, cortePablo, cubreMarta, consulta]) {
      const r = validarPedido(p, { adjuntos: 0 })
      expect(r.ok, JSON.stringify(r)).toBe(true)
    }
  })

  it('pone los valores por defecto («Aconsejadme», «No lo sé»)', () => {
    const r = validarPedido({ producto: 'encimera', canal: 'whatsapp', contacto: { nombre: 'Luis' }, datos: { tramos_cm: ['180'] } })
    expect(r.ok).toBe(true)
    if (!r.ok || r.pedido.producto !== 'encimera') return
    expect(r.pedido.datos.material).toBe('aconsejadme')
    expect(r.pedido.datos.huecos).toEqual(['no_lo_se'])
    expect(r.pedido.datos.entrega).toBe('no_lo_se')
    expect(r.pedido.contacto.profesional).toBe(false)
  })

  it('encimera: mínimo = nombre + largo o foto', () => {
    const sinLargo = copia(encimeraLaura)
    sinLargo.datos.tramos_cm = []
    const r = validarPedido(sinLargo, { adjuntos: 0 })
    expect(r).toEqual({ ok: false, campos: { 'datos.tramos_cm.0': ERRORES.largo } })
    expect(validarPedido(sinLargo, { adjuntos: 1 }).ok).toBe(true)

    const sinNombre = copia(encimeraLaura)
    sinNombre.contacto.nombre = '   '
    const r2 = validarPedido(sinNombre)
    expect(r2.ok).toBe(false)
    if (!r2.ok) expect(r2.campos['contacto.nombre']).toBe(ERRORES.nombre)
  })

  it('acepta medidas con coma decimal y las rechaza si no son números', () => {
    const p = copia(encimeraLaura) as Record<string, any> // eslint-disable-line @typescript-eslint/no-explicit-any
    p.datos.fondo_cm = '62,5'
    const r = validarPedido(p)
    expect(r.ok && r.pedido.producto === 'encimera' && r.pedido.datos.fondo_cm).toBe(62.5)
    p.datos.fondo_cm = 'sesenta'
    const r2 = validarPedido(p)
    expect(r2.ok).toBe(false)
    if (!r2.ok) expect(r2.campos['datos.fondo_cm']).toBe(ERRORES.medida)
  })

  it('por la web hace falta teléfono o email; por WhatsApp no', () => {
    const web = { ...copia(encimeraLaura), canal: 'web' }
    const r = validarPedido(web)
    expect(r.ok).toBe(false)
    if (!r.ok) expect(r.campos['contacto.telefono']).toBe(ERRORES.contacto)
    expect(validarPedido({ ...web, contacto: { nombre: 'Laura', email: 'laura@example.com' } }).ok).toBe(true)
    expect(validarPedido({ ...web, contacto: { nombre: 'Laura', telefono: '600 11 22 33' } }).ok).toBe(true)
  })

  it('valida teléfono, email y código postal', () => {
    const r = validarPedido({ ...copia(consulta), contacto: { nombre: 'Ana', telefono: '12', email: 'ana@', codigo_postal: '280' } })
    expect(r.ok).toBe(false)
    if (r.ok) return
    expect(r.campos['contacto.telefono']).toBe(ERRORES.telefono)
    expect(r.campos['contacto.email']).toBe(ERRORES.email)
    expect(r.campos['contacto.codigo_postal']).toBe(ERRORES.codigoPostal)
  })

  it('pide código postal si hay que llevarlo o instalarlo', () => {
    const e = copia(encimeraLaura)
    e.datos.entrega = 'instalada'
    const r = validarPedido(e)
    expect(!r.ok && r.campos['contacto.codigo_postal']).toBe(ERRORES.codigoPostal)
    const c = copia(cubreMarta) as Record<string, any> // eslint-disable-line @typescript-eslint/no-explicit-any
    delete c.contacto.codigo_postal
    const r2 = validarPedido(c)
    expect(!r2.ok && r2.campos['contacto.codigo_postal']).toBe(ERRORES.codigoPostal)
  })

  it('corte: archivo obligatorio en A, piezas y tablero en B, idea o foto en C', () => {
    const a = { ...copia(cortePablo), datos: { entrada: 'archivo' } }
    expect(validarPedido(a, { adjuntos: 0 })).toEqual({ ok: false, campos: { adjuntos: ERRORES.archivo } })
    expect(validarPedido(a, { adjuntos: 1 }).ok).toBe(true)

    const b = { ...copia(cortePablo), datos: { entrada: 'piezas', piezas: [] } }
    const rb = validarPedido(b)
    expect(!rb.ok && rb.campos).toEqual({ 'datos.piezas': ERRORES.pieza, 'datos.tablero': ERRORES.tablero })

    const c = { ...copia(cortePablo), datos: { entrada: 'idea', idea: 'estantería de 180 x 80 con 5 baldas' } }
    expect(validarPedido(c).ok).toBe(true)
    const c2 = { ...copia(cortePablo), datos: { entrada: 'idea' } }
    const rc = validarPedido(c2)
    expect(!rc.ok && rc.campos['datos.idea']).toBe(ERRORES.idea)
  })

  it('corte: rechaza piezas con medidas imposibles', () => {
    const b = copia(cortePablo)
    b.datos.piezas[0].largo_mm = -5
    const r = validarPedido(b)
    expect(!r.ok && r.campos['datos.piezas.0.largo_mm']).toBe(ERRORES.medida)
  })

  it('cubrerradiador: medidas del radiador o foto', () => {
    const c = copia(cubreMarta) as Record<string, any> // eslint-disable-line @typescript-eslint/no-explicit-any
    c.datos.radiador_cm = { ancho: 80 }
    const r = validarPedido(c)
    expect(!r.ok && r.campos['datos.radiador_cm']).toBe(ERRORES.medidaRadiador)
    expect(validarPedido(c, { adjuntos: 1 }).ok).toBe(true)
  })

  it('general: texto o foto, y teléfono si pide que le llamen', () => {
    const r = validarPedido({ producto: 'general', canal: 'whatsapp', contacto: { nombre: 'Ana' }, datos: {} })
    expect(!r.ok && r.campos['datos.texto']).toBe(ERRORES.consulta)
    const r2 = validarPedido({ producto: 'general', canal: 'whatsapp', contacto: { nombre: 'Ana', franja: 'manana' }, datos: { texto: 'Hola' } })
    expect(!r2.ok && r2.campos['contacto.telefono']).toBe(ERRORES.telefonoLlamada)
  })

  it('rechaza producto desconocido y opciones que no existen', () => {
    const r = validarPedido({ producto: 'cohete', contacto: { nombre: 'X' } })
    expect(r.ok).toBe(false)
    if (!r.ok) expect(Object.keys(r.campos)).toContain('producto')
    const e = copia(encimeraLaura)
    e.datos.material = 'oro'
    const r2 = validarPedido(e)
    expect(!r2.ok && r2.campos['datos.material']).toBe(ERRORES.opcion)
  })

  it('ignora campos que no son del esquema (ref, adjuntos que manda el cliente)', () => {
    const r = validarPedido({ ...copia(encimeraLaura), ref: 'ENC-0101-AAA', adjuntos: [{ nombre: 'x' }], extra: 1 })
    expect(r.ok).toBe(true)
    if (r.ok) {
      expect('ref' in r.pedido).toBe(false)
      expect('extra' in r.pedido).toBe(false)
    }
  })

  it('limita la longitud de los textos', () => {
    const r = validarPedido({ ...copia(consulta), datos: { texto: 'a'.repeat(2001) } })
    expect(!r.ok && r.campos['datos.texto']).toBe(ERRORES.largoTexto)
  })
})
