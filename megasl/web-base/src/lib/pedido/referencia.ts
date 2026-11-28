// Referencia legible del pedido: ENC-2811-7Q4 (producto, día y mes en Madrid, tres caracteres).
// recorridos.md §1.10. Con servidor la da el servidor; en la demo, el navegador (misma función).
import { PREFIJO_REF } from './opciones'

/** Sin 0/O, 1/I/L ni U/V: que se pueda dictar por teléfono sin confusiones. 29 símbolos → 24.389 por día y producto. */
export const ALFABETO_REF = '23456789ABCDEFGHJKMNPQRSTWXYZ'

export type ProductoRef = keyof typeof PREFIJO_REF

/** Día y mes en hora de Madrid, como «2811». */
export function diaMesMadrid(fecha: Date): string {
  const partes = new Intl.DateTimeFormat('es-ES', { timeZone: 'Europe/Madrid', day: '2-digit', month: '2-digit' }).formatToParts(fecha)
  const dia = partes.find((p) => p.type === 'day')?.value ?? '00'
  const mes = partes.find((p) => p.type === 'month')?.value ?? '00'
  return `${dia}${mes}`
}

/** Fecha ISO con el desfase de Madrid, como «2026-11-28T12:40:00+01:00». */
export function fechaMadridISO(fecha: Date): string {
  const f = new Intl.DateTimeFormat('sv-SE', {
    timeZone: 'Europe/Madrid',
    year: 'numeric',
    month: '2-digit',
    day: '2-digit',
    hour: '2-digit',
    minute: '2-digit',
    second: '2-digit',
    hourCycle: 'h23',
  }).format(fecha)
  const local = Date.parse(f.replace(' ', 'T') + 'Z')
  const minutos = Math.round((local - Math.floor(fecha.getTime() / 1000) * 1000) / 60000)
  const signo = minutos >= 0 ? '+' : '-'
  const abs = Math.abs(minutos)
  const hh = String(Math.floor(abs / 60)).padStart(2, '0')
  const mm = String(abs % 60).padStart(2, '0')
  return `${f.replace(' ', 'T')}${signo}${hh}:${mm}`
}

function sufijoAleatorio(n = 3): string {
  const bytes = new Uint8Array(n)
  globalThis.crypto.getRandomValues(bytes)
  // 256 no es múltiplo de 29: se descartan los valores altos para que no haya sesgo.
  let s = ''
  for (let i = 0; i < n; i++) {
    let b = bytes[i]
    while (b >= 256 - (256 % ALFABETO_REF.length)) {
      const extra = new Uint8Array(1)
      globalThis.crypto.getRandomValues(extra)
      b = extra[0]
    }
    s += ALFABETO_REF[b % ALFABETO_REF.length]
  }
  return s
}

export function crearReferencia(producto: ProductoRef, fecha: Date = new Date()): string {
  return `${PREFIJO_REF[producto]}-${diaMesMadrid(fecha)}-${sufijoAleatorio()}`
}

export const PATRON_REF = new RegExp(`^(${Object.values(PREFIJO_REF).join('|')})-\\d{4}-[${ALFABETO_REF}]{3}$`)
