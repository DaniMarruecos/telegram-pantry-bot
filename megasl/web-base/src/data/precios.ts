// Precios publicados que el negocio edita en el panel (colección «materiales» del back).
// Todos llevan `confirmado: false` hasta que MEGA confirme la vigencia (pregunta 10).
import { getEntry } from 'astro:content'

export const eur = (n: number) => n.toLocaleString('es-ES', { minimumFractionDigits: 2, maximumFractionDigits: 2 }) + ' €'

export async function preciosTablero() {
  const [blanca, cactus, canto] = await Promise.all([
    getEntry('materiales', 'melamina-blanca'),
    getEntry('materiales', 'melamina-textil-cactus'),
    getEntry('materiales', 'canto-pvc'),
  ])
  const porGrosor = (e: typeof blanca) =>
    Object.fromEntries((e?.data.formatos ?? []).filter((f) => f.precio).map((f) => [String(f.grosor_mm), f.precio!.importe]))
  const fecha = blanca?.data.fecha_dato ? new Date(blanca.data.fecha_dato).toLocaleDateString('es-ES', { timeZone: 'Europe/Madrid' }) : ''
  return {
    blanca: porGrosor(blanca) as Record<string, number>,
    cactus: porGrosor(cactus) as Record<string, number>,
    cantoMetro: canto?.data.precio?.importe ?? 1.95,
    fecha,
    confirmado: Boolean(blanca?.data.confirmado && canto?.data.confirmado),
  }
}
