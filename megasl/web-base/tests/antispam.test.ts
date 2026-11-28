import { describe, expect, it } from 'vitest'
import { comprobarAltcha, esRobot, ipCliente, LimiteEnvios } from '../src/lib/servidor/antispam'
import { revisarAdjuntos, LIMITES, nombreSeguro } from '../src/lib/servidor/adjuntos'
import { archivo, BYTES, CLAVE_ALTCHA, solucionAltcha } from './ayudas'

describe('ALTCHA autoalojado', () => {
  it('acepta un reto bien resuelto una sola vez', async () => {
    const carga = await solucionAltcha()
    expect(await comprobarAltcha(carga, CLAVE_ALTCHA)).toEqual({ ok: true })
    expect(await comprobarAltcha(carga, CLAVE_ALTCHA)).toEqual({ ok: false, motivo: 'repetido' })
  })

  it('rechaza retos firmados con otra clave', async () => {
    const carga = await solucionAltcha('otra-clave-distinta-de-la-del-servidor-000')
    expect(await comprobarAltcha(carga, CLAVE_ALTCHA)).toEqual({ ok: false, motivo: 'invalido' })
  })

  it('rechaza una solución manipulada', async () => {
    const datos = JSON.parse(atob(await solucionAltcha()))
    const k = datos.solution.derivedKey as string
    datos.solution.derivedKey = (k[0] === '0' ? '1' : '0') + k.slice(1)
    expect(await comprobarAltcha(btoa(JSON.stringify(datos)), CLAVE_ALTCHA)).toEqual({ ok: false, motivo: 'invalido' })
  })

  it('rechaza retos caducados', async () => {
    const carga = await solucionAltcha(CLAVE_ALTCHA, Date.now() - 60 * 60 * 1000)
    expect(await comprobarAltcha(carga, CLAVE_ALTCHA)).toEqual({ ok: false, motivo: 'caducado' })
  })

  it('rechaza cargas vacías o basura', async () => {
    expect(await comprobarAltcha(null, CLAVE_ALTCHA)).toEqual({ ok: false, motivo: 'falta' })
    expect(await comprobarAltcha('no-es-base64-%%%', CLAVE_ALTCHA)).toEqual({ ok: false, motivo: 'invalido' })
    expect(await comprobarAltcha(btoa('{"a":1}'), CLAVE_ALTCHA)).toEqual({ ok: false, motivo: 'invalido' })
  })
})

describe('campo trampa', () => {
  it('vacío = persona; con algo = robot', () => {
    expect(esRobot('')).toBe(false)
    expect(esRobot(null)).toBe(false)
    expect(esRobot('  ')).toBe(false)
    expect(esRobot('https://spam.example')).toBe(true)
  })
})

describe('límite de envíos', () => {
  it('corta al pasar del límite por hora y deja pasar a la hora siguiente', () => {
    const l = new LimiteEnvios(2, 10)
    const t = 1_000_000_000
    expect(l.intentar('1.2.3.4', t).ok).toBe(true)
    expect(l.intentar('1.2.3.4', t + 1).ok).toBe(true)
    const r = l.intentar('1.2.3.4', t + 2)
    expect(r.ok).toBe(false)
    if (!r.ok) expect(r.esperaSegundos).toBeGreaterThan(3500)
    expect(l.intentar('5.6.7.8', t + 2).ok).toBe(true)
    expect(l.intentar('1.2.3.4', t + 3600_001).ok).toBe(true)
  })

  it('corta al pasar del límite por día', () => {
    const l = new LimiteEnvios(100, 3)
    const t = 2_000_000_000
    for (let i = 0; i < 3; i++) expect(l.intentar('ip', t + i * 3600_000).ok).toBe(true)
    expect(l.intentar('ip', t + 4 * 3600_000).ok).toBe(false)
  })

  it('IP: la de la conexión, o la que añade el proxy de confianza', () => {
    const h = new Headers({ 'x-forwarded-for': '6.6.6.6, 203.0.113.9' })
    expect(ipCliente(h, '10.0.0.1', 0)).toBe('10.0.0.1')
    expect(ipCliente(h, '10.0.0.1', 1)).toBe('203.0.113.9')
    expect(ipCliente(new Headers(), '10.0.0.1', 1)).toBe('10.0.0.1')
  })
})

describe('adjuntos', () => {
  it('acepta fotos (también HEIC), PDF y, en corte, Excel y CSV', async () => {
    const r = await revisarAdjuntos(
      [archivo('Cocina 1.JPG', BYTES.jpg), archivo('plano.pdf', BYTES.pdf), archivo('IMG_0001.HEIC', BYTES.heic), archivo('despiece.xlsx', BYTES.xlsx), archivo('piezas.csv', BYTES.csv)],
      'corte',
    )
    expect(r.ok).toBe(true)
    if (r.ok) expect(r.archivos.map((a) => [a.nombre, a.tipo])).toEqual([
      ['Cocina-1.jpg', 'image/jpeg'],
      ['plano.pdf', 'application/pdf'],
      ['IMG_0001.heic', 'image/heic'],
      ['despiece.xlsx', 'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet'],
      ['piezas.csv', 'text/csv'],
    ])
  })

  it('Excel y CSV solo en corte', async () => {
    const r = await revisarAdjuntos([archivo('despiece.xlsx', BYTES.xlsx)], 'encimera')
    expect(r.ok).toBe(false)
  })

  it('rechaza un archivo que no es lo que dice su extensión', async () => {
    const r = await revisarAdjuntos([archivo('foto.jpg', new TextEncoder().encode('<?php echo 1;'), 'image/jpeg')], 'encimera')
    expect(r).toEqual({ ok: false, error: '«foto.jpg» no parece un archivo .jpg válido.' })
  })

  it('rechaza ejecutables y tipos no previstos', async () => {
    const r = await revisarAdjuntos([archivo('virus.exe', new Uint8Array([0x4d, 0x5a]))], 'corte')
    expect(r.ok).toBe(false)
  })

  it('limita número y tamaño', async () => {
    const seis = Array.from({ length: 6 }, (_, i) => archivo(`f${i}.png`, BYTES.png))
    expect((await revisarAdjuntos(seis, 'encimera')).ok).toBe(false)
    const grande = new Uint8Array(LIMITES.bytesArchivo + 1)
    grande.set(BYTES.jpg)
    const r = await revisarAdjuntos([archivo('grande.jpg', grande)], 'encimera')
    expect(r).toEqual({ ok: false, error: '«grande.jpg» pesa más de 15 MB.' })
  })

  it('limpia los nombres (sin rutas ni caracteres raros)', () => {
    expect(nombreSeguro('../../etc/passwd.jpg', 'jpg', 0)).toBe('etc-passwd.jpg')
    expect(nombreSeguro('Encimera baño ñ.png', 'png', 0)).toBe('Encimera-bano-n.png')
    expect(nombreSeguro('....pdf', 'pdf', 2)).toBe('adjunto-3.pdf')
  })
})
