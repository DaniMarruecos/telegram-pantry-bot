import { describe, expect, it } from 'vitest'
import { validarPedido, type DatosPedido } from '../src/lib/pedido/esquema'
import {
  asuntoEmail,
  calcularMueble,
  csvPiezas,
  emailAcuse,
  emailNegocio,
  enlaceWhatsApp,
  sitioDesdeOrigen,
  telefonoInternacional,
  textoWhatsApp,
  type PedidoParaTexto,
} from '../src/lib/pedido/mensajes'
import { crearReferencia, diaMesMadrid, fechaMadridISO, PATRON_REF } from '../src/lib/pedido/referencia'
import { consulta, cortePablo, cubreMarta, encimeraLaura } from './ayudas'

function pedido(entrada: unknown, ref: string, adjuntos = 0, extra: Partial<PedidoParaTexto> = {}): PedidoParaTexto {
  const r = validarPedido(entrada, { adjuntos })
  if (!r.ok) throw new Error(JSON.stringify(r.campos))
  return {
    ...(r.pedido as DatosPedido),
    ref,
    fecha: '2026-11-28T12:40:00+01:00',
    adjuntos: Array.from({ length: adjuntos }, (_, i) => ({ nombre: `foto-${i + 1}.jpg`, tipo: 'image/jpeg', bytes: 1_840_000 })),
    ...extra,
  } as PedidoParaTexto
}

describe('referencia', () => {
  it('tiene la forma ENC-2811-7Q4 con la fecha de Madrid', () => {
    const ref = crearReferencia('encimera', new Date('2026-11-28T12:00:00Z'))
    expect(ref).toMatch(/^ENC-2811-[23456789ABCDEFGHJKMNPQRSTWXYZ]{3}$/)
    expect(PATRON_REF.test(ref)).toBe(true)
    expect(crearReferencia('general')).toMatch(/^CON-/)
    expect(crearReferencia('corte')).toMatch(/^COR-/)
    expect(crearReferencia('cubrerradiador')).toMatch(/^CUB-/)
  })

  it('usa el día de Madrid, no el de UTC', () => {
    expect(diaMesMadrid(new Date('2026-11-28T23:30:00Z'))).toBe('2911')
    expect(fechaMadridISO(new Date('2026-11-28T11:40:00Z'))).toBe('2026-11-28T12:40:00+01:00')
    expect(fechaMadridISO(new Date('2026-07-01T10:00:00Z'))).toBe('2026-07-01T12:00:00+02:00')
  })

  it('no repite referencias en 500 pedidos seguidos (casi nunca)', () => {
    const refs = new Set(Array.from({ length: 500 }, () => crearReferencia('corte')))
    expect(refs.size).toBeGreaterThan(490)
  })
})

describe('texto de WhatsApp (los ejemplos de recorridos.md)', () => {
  it('encimera en L de Laura', () => {
    expect(textoWhatsApp(pedido(encimeraLaura, 'ENC-2811-7Q4', 1))).toBe(
      [
        'Hola, soy Laura. Os pido precio de una encimera (ref. ENC-2811-7Q4).',
        '- Para: cocina',
        '- Material: compacto',
        '- Forma: en L. Tramo 1: 240 cm. Tramo 2: 120 cm. Fondo: 62 cm',
        '- Grosor: el que me aconsejéis',
        '- Huecos: placa y fregadero',
        '- La quiero: la recojo en Mendívil 24',
        '- Foto: os la mando ahora por aquí',
        'Enviado desde megasl.com/encimeras',
      ].join('\n'),
    )
  })

  it('pieza sencilla: tres líneas y la foto', () => {
    const p = pedido(
      { producto: 'encimera', canal: 'whatsapp', contacto: { nombre: 'Rosa' }, datos: { uso: 'lavadora', tramos_cm: [120], fondo_cm: 60 } },
      'ENC-2811-AAA',
      1,
    )
    expect(textoWhatsApp(p)).toBe(
      [
        'Hola, soy Rosa. Os pido precio de una encimera (ref. ENC-2811-AAA).',
        '- Para: lavadora y secadora',
        '- Material: que me aconsejéis',
        '- Medidas: 120 cm de largo, 60 cm de fondo',
        '- Foto: os la mando ahora por aquí',
        'Enviado desde megasl.com',
      ].join('\n'),
    )
  })

  it('despiece de Pablo', () => {
    expect(textoWhatsApp(pedido(cortePablo, 'COR-2811-K3D'))).toBe(
      [
        'Hola, soy Pablo. Os paso un despiece para cortar (ref. COR-2811-K3D).',
        'Tablero: melamina blanca 16 mm. Canto: PVC.',
        'Piezas (uds x largo x ancho en mm):',
        '- 2 x 720 x 560, canto en 1 largo',
        '- 4 x 560 x 300, sin canto',
        '- 1 x 1200 x 560, canto en 2 largos y 1 ancho',
        'Mecanizado: bisagras en las 2 puertas',
        'Lo recojo en Mendívil 24. Sin prisa.',
        'Soy profesional.',
        'Enviado desde megasl.com/corte-de-tableros',
      ].join('\n'),
    )
  })

  it('cubrerradiador de Marta', () => {
    expect(textoWhatsApp(pedido(cubreMarta, 'CUB-2811-P8M', 1))).toBe(
      [
        'Hola, soy Marta. Os pido precio de un cubrerradiador (ref. CUB-2811-P8M).',
        '- Modelo: Serena, lacado blanco',
        '- Radiador: 80 x 65 x 10 cm (mueble: 85 x 68 x 15 cm)',
        '- Hay rodapié',
        '- Instalado en 28018',
        '- Foto: os la mando ahora por aquí',
        'Enviado desde megasl.com/cubrerradiadores',
      ].join('\n'),
    )
  })

  it('con servidor, la foto «va con el pedido»', () => {
    const t = textoWhatsApp(pedido(encimeraLaura, 'ENC-2811-7Q4', 2), { adjuntosEnPedido: true })
    expect(t).toContain('- Fotos o archivos (2): van con el pedido ENC-2811-7Q4')
  })

  it('enlace wa.me con el texto codificado', () => {
    expect(telefonoInternacional('660 079 491')).toBe('34660079491')
    expect(telefonoInternacional('+34 660 079 491')).toBe('34660079491')
    expect(telefonoInternacional('0034660079491')).toBe('34660079491')
    const e = enlaceWhatsApp('660 079 491', 'Hola, ¿qué tal?\nSegunda línea')
    expect(e).toBe('https://wa.me/34660079491?text=Hola%2C%20%C2%BFqu%C3%A9%20tal%3F%0ASegunda%20l%C3%ADnea')
  })

  it('saca la página de origen', () => {
    expect(sitioDesdeOrigen('https://www.megasl.com/encimeras/')).toBe('megasl.com/encimeras')
    expect(sitioDesdeOrigen(undefined)).toBe('megasl.com')
  })
})

describe('email a MEGA', () => {
  it('asuntos como en recorridos.md', () => {
    expect(asuntoEmail(pedido(encimeraLaura, 'ENC-2811-7Q4', 1))).toBe('Encimera | compacto | en L 240 + 120 cm | Laura | ENC-2811-7Q4')
    expect(asuntoEmail(pedido(cortePablo, 'COR-2811-K3D'))).toBe('Corte | melamina blanca 16 | 7 piezas | Pablo | COR-2811-K3D')
    expect(asuntoEmail(pedido(cubreMarta, 'CUB-2811-P8M'))).toBe('Cubrerradiador | Serena | 80 x 65 x 10 cm | Marta | CUB-2811-P8M')
    expect(asuntoEmail(pedido(consulta, 'CON-2811-ABC'))).toBe('Consulta | Quiero saber si tenéis tablero OSB de 18… | Ana | CON-2811-ABC')
  })

  it('lleva las mismas líneas que WhatsApp, contacto pulsable y adjuntos', () => {
    const p = pedido({ ...encimeraLaura, canal: 'web', contacto: { nombre: 'Laura', telefono: '600 111 222', email: 'laura@example.com' } }, 'ENC-2811-7Q4', 1)
    const e = emailNegocio(p, { adjuntosEnPedido: true })
    expect(e.responderA).toBe('laura@example.com')
    expect(e.texto).toContain('- Forma: en L. Tramo 1: 240 cm. Tramo 2: 120 cm. Fondo: 62 cm')
    expect(e.texto).toContain('Llamar: 600 111 222 → tel:+34600111222')
    expect(e.texto).toContain('Responder por WhatsApp')
    expect(e.texto).toContain(encodeURIComponent('Hola Laura, te escribimos de Maderas Eugenio García por tu encimera ENC-2811-7Q4'))
    expect(e.texto).toContain('Adjuntos: foto-1.jpg (1,8 MB)')
    expect(e.texto).toContain('Página: https://www.megasl.com/encimeras/')
    expect(e.html).toContain('href="https://wa.me/34600111222?text=')
  })

  it('escapa el HTML de lo que escribe el cliente', () => {
    const p = pedido({ ...consulta, contacto: { nombre: '<script>alert(1)</script>', telefono: '600111222' } }, 'CON-2811-ABC')
    const e = emailNegocio(p)
    expect(e.html).not.toContain('<script>alert(1)</script>')
    expect(e.html).toContain('&lt;script&gt;alert(1)&lt;/script&gt;')
  })

  it('el asunto no admite saltos de línea', () => {
    const p = pedido({ ...consulta, datos: { texto: 'línea 1\nBcc: alguien@example.com' } }, 'CON-2811-ABC')
    expect(asuntoEmail(p)).not.toMatch(/[\r\n]/)
  })
})

describe('acuse al cliente', () => {
  it('lleva referencia, resumen, qué pasa ahora y teléfono', () => {
    const p = pedido({ ...encimeraLaura, canal: 'web', contacto: { nombre: 'Laura', email: 'laura@example.com' } }, 'ENC-2811-7Q4', 1)
    const a = emailAcuse(p, { negocio: { nombre: 'Maderas Eugenio García', telefono: '915 510 262', direccion: 'Calle Mendívil 24, 28038 Madrid', horario: 'lunes a jueves, 9–13 y 16–19' } })
    expect(a.asunto).toBe('Tu pedido ENC-2811-7Q4 en Maderas Eugenio García')
    expect(a.texto).toContain('Tu referencia es ENC-2811-7Q4')
    expect(a.texto).toContain('- Material: compacto')
    expect(a.texto).toContain('te contestamos con el precio en horario de tienda')
    expect(a.texto).toContain('llámanos al 915 510 262')
    expect(a.texto).toContain('Horario: lunes a jueves, 9–13 y 16–19')
    expect(a.texto).not.toContain('!')
  })
})

describe('CSV del despiece', () => {
  it('usa la plantilla L1/L2/A1/A2 con «;» y BOM', () => {
    const csv = csvPiezas(pedido(cortePablo, 'COR-2811-K3D'))!
    const filas = csv.replace('﻿', '').trim().split('\r\n')
    expect(csv.startsWith('﻿')).toBe(true)
    expect(filas[0]).toBe('Ref;Uds;Largo (mm);Ancho (mm);Grosor (mm);Material/decorado;Veta (L/A/—);Canto L1;Canto L2;Canto A1;Canto A2;Mecanizado/observaciones')
    expect(filas[1]).toBe('1;2;720;560;16;melamina blanca;—;PVC;;;;')
    expect(filas[2]).toBe('2;4;560;300;16;melamina blanca;—;;;;;')
    expect(filas[3]).toBe('3;1;1200;560;16;melamina blanca;—;;;;;Canto: en 2 largos y 1 ancho')
  })

  it('no hay CSV si no hay piezas', () => {
    expect(csvPiezas(pedido(encimeraLaura, 'ENC-2811-7Q4'))).toBeNull()
  })
})

describe('medida del mueble', () => {
  it('suma la regla del modelo y no inventa si la regla está incompleta', () => {
    expect(calcularMueble({ ancho: 80, alto: 65, fondo: 10 }, { ancho: 5, alto: 3, fondo: 5 })).toEqual({ ancho: 85, alto: 68, fondo: 15 })
    expect(calcularMueble({ ancho: 80, alto: 65, fondo: 10 }, { ancho: 8, alto: null, fondo: null })).toBeNull()
    expect(calcularMueble({ ancho: 80 }, { ancho: 5, alto: 3, fondo: 5 })).toBeNull()
  })
})
