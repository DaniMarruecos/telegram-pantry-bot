// Copia de los adjuntos en disco, solo si ADJUNTOS_DIR está puesto (VPS o disco persistente).
// El archivo de referencia es el email que recibe MEGA; esto es una copia de seguridad.
import { mkdir, writeFile } from 'node:fs/promises'
import { join } from 'node:path'
import type { ArchivoAceptado } from './adjuntos'
import { PATRON_REF } from '../pedido/referencia'

export function guardarEnDisco(dir: string) {
  return async (ref: string, archivos: ArchivoAceptado[]) => {
    if (!PATRON_REF.test(ref)) throw new Error('Referencia no válida')
    const carpeta = join(dir, ref)
    await mkdir(carpeta, { recursive: true, mode: 0o750 })
    // Los nombres ya vienen saneados (nombreSeguro): sin rutas ni «..».
    for (const a of archivos) await writeFile(join(carpeta, a.nombre), a.contenido, { mode: 0o640, flag: 'wx' })
  }
}
