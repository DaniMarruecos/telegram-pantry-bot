// Junta las dependencias del back una sola vez por proceso (los límites de envío viven en memoria).
import { getCollection, getEntry } from 'astro:content'
import { getSecret } from 'astro:env/server'
import { negocioParaMensajes, reglasCubrerradiador } from '../contenido'
import { NEGOCIO_POR_DEFECTO } from '../pedido/mensajes'
import { LimiteEnvios } from './antispam'
import { leerConfig, type ConfigBack } from './config'
import { crearTransporte } from './correo'
import type { Dependencias } from './presupuesto'

let cache: Promise<Dependencias> | null = null

export function config(): ConfigBack {
  return leerConfig((nombre) => getSecret(nombre))
}

async function crear(): Promise<Dependencias> {
  const c = config()
  const entrada = await getEntry('negocio', 'megasl')
  const negocio = entrada ? negocioParaMensajes(entrada.data) : { ...NEGOCIO_POR_DEFECTO, whatsapp: null }
  const modelos = await getCollection('cubrerradiadores')
  let guardar: Dependencias['guardar']
  if (c.adjuntosDir) {
    const { guardarEnDisco } = await import('./disco')
    guardar = guardarEnDisco(c.adjuntosDir)
  }
  return {
    config: c,
    transporte: crearTransporte(c),
    limiteIntentos: new LimiteEnvios(Math.max(30, c.limiteHora * 6), Math.max(100, c.limiteDia * 5)),
    limiteEnvios: new LimiteEnvios(c.limiteHora, c.limiteDia),
    negocio,
    reglasCubre: reglasCubrerradiador(modelos.map((m) => m.data)),
    guardar,
    registro: (evento, datos) => console.info(JSON.stringify({ evento, ...datos })),
  }
}

export function dependencias(): Promise<Dependencias> {
  cache ??= crear()
  return cache
}
