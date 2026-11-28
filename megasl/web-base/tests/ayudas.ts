// Ayudas compartidas por los tests: pedidos de ejemplo (los de recorridos.md) y la solución ALTCHA.
import { solveChallenge } from 'altcha-lib'
import { deriveKey } from 'altcha-lib/algorithms/pbkdf2'
import { crearReto } from '../src/lib/servidor/antispam'

export const CLAVE_ALTCHA = 'clave-de-prueba-solo-para-tests-0123456789'

/** Resuelve un reto como lo haría el widget en el navegador y devuelve la carga en base64. */
export async function solucionAltcha(clave = CLAVE_ALTCHA, ahora = Date.now()): Promise<string> {
  const challenge = await crearReto(clave, 100, ahora)
  const solution = await solveChallenge({ challenge, deriveKey })
  if (!solution) throw new Error('No se resolvió el reto')
  return btoa(JSON.stringify({ challenge, solution }))
}

export const encimeraLaura = {
  producto: 'encimera',
  origen: 'https://www.megasl.com/encimeras/',
  canal: 'whatsapp',
  contacto: { nombre: 'Laura' },
  datos: {
    uso: 'cocina',
    material: 'compacto',
    forma: 'L',
    tramos_cm: [240, 120],
    fondo_cm: 62,
    huecos: ['placa', 'fregadero'],
    entrega: 'recoger',
  },
}

export const cortePablo = {
  producto: 'corte',
  origen: 'https://www.megasl.com/corte-de-tableros/',
  canal: 'whatsapp',
  contacto: { nombre: 'Pablo', profesional: true },
  datos: {
    entrada: 'piezas',
    tablero: 'melamina',
    decorado: 'blanca',
    grosor: '16',
    canto: 'pvc',
    mecanizado: ['bisagras'],
    mecanizado_otro: 'en las 2 puertas',
    piezas: [
      { uds: 2, largo_mm: 720, ancho_mm: 560, canto: '1_largo' },
      { uds: 4, largo_mm: 560, ancho_mm: 300, canto: 'ninguno' },
      { uds: 1, largo_mm: 1200, ancho_mm: 560, canto: 'otro', canto_otro: 'en 2 largos y 1 ancho' },
    ],
  },
}

export const cubreMarta = {
  producto: 'cubrerradiador',
  origen: 'https://www.megasl.com/cubrerradiadores/',
  canal: 'whatsapp',
  contacto: { nombre: 'Marta', codigo_postal: '28018' },
  datos: {
    modelo: 'serena',
    radiador_cm: { ancho: 80, alto: 65, fondo: 10 },
    mueble_cm: { ancho: 85, alto: 68, fondo: 15 },
    acabado: 'lacado_blanco',
    rodapie: 'si',
    instalado: true,
  },
}

export const consulta = {
  producto: 'general',
  canal: 'web',
  contacto: { nombre: 'Ana', telefono: '600 111 222', franja: 'tarde' },
  datos: { texto: 'Quiero saber si tenéis tablero OSB de 18 mm.' },
}

/** Bytes mínimos con la firma de cada tipo. */
export const BYTES = {
  jpg: new Uint8Array([0xff, 0xd8, 0xff, 0xe0, 0, 0x10, 0x4a, 0x46, 0x49, 0x46]),
  png: new Uint8Array([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]),
  pdf: new TextEncoder().encode('%PDF-1.7\n%âã'),
  heic: new Uint8Array([0, 0, 0, 0x18, ...new TextEncoder().encode('ftypheic'), 0, 0, 0, 0]),
  xlsx: new Uint8Array([0x50, 0x4b, 0x03, 0x04, 0x14, 0, 0, 0]),
  csv: new TextEncoder().encode('Uds;Largo;Ancho\n2;720;560\n'),
}

export const archivo = (nombre: string, bytes: Uint8Array, tipo = 'application/octet-stream') => new File([bytes as Uint8Array<ArrayBuffer>], nombre, { type: tipo })
