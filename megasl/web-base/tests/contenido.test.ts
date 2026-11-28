// Los YAML de src/content cumplen sus esquemas, y el panel (public/admin/config.yml) edita los mismos campos.
import { readdirSync, readFileSync } from 'node:fs'
import { join } from 'node:path'
import { describe, expect, it } from 'vitest'
import { parse } from 'yaml'
import { horarioTexto, jsonLdNegocio, negocioParaMensajes, reglasCubrerradiador } from '../src/lib/contenido'
import { esquemas, type Negocio } from '../src/lib/contenido-esquemas'

const RAIZ = join(import.meta.dirname, '..')
const leer = (ruta: string) => parse(readFileSync(join(RAIZ, ruta), 'utf8'))
const carpeta = (c: string) => readdirSync(join(RAIZ, 'src/content', c)).filter((f) => f.endsWith('.yml'))

const COLECCIONES: [string, keyof typeof esquemas][] = [
  ['negocio', 'negocio'],
  ['textos', 'textos'],
  ['productos', 'producto'],
  ['materiales', 'material'],
  ['cubrerradiadores', 'cubrerradiador'],
]

describe('contenido', () => {
  for (const [c, esquema] of COLECCIONES)
    it(`los ficheros de ${c} cumplen el esquema`, () => {
      const ficheros = carpeta(c)
      expect(ficheros.length).toBeGreaterThan(0)
      for (const f of ficheros) {
        const r = esquemas[esquema].safeParse(leer(`src/content/${c}/${f}`))
        expect(r.success, `${c}/${f}: ${JSON.stringify(r.error?.issues)}`).toBe(true)
      }
    })

  it('el panel edita exactamente los campos de cada esquema', () => {
    const panel = leer('public/admin/config.yml')
    const campos = (fields: { name: string }[]) => fields.map((f) => f.name).sort()
    const forma = (e: keyof typeof esquemas) => Object.keys(esquemas[e].shape).sort()
    const ajustes = panel.collections.find((c: { name: string }) => c.name === 'ajustes')
    expect(campos(ajustes.files.find((f: { name: string }) => f.name === 'negocio').fields)).toEqual(forma('negocio'))
    expect(campos(ajustes.files.find((f: { name: string }) => f.name === 'textos').fields)).toEqual(forma('textos'))
    for (const [c, e] of [['productos', 'producto'], ['materiales', 'material'], ['cubrerradiadores', 'cubrerradiador']] as const) {
      const col = panel.collections.find((x: { name: string }) => x.name === c)
      expect(col.folder).toBe(`src/content/${c}`)
      expect(campos(col.fields)).toEqual(forma(e))
    }
  })

  it('el precio de la melamina blanca es el publicado (megasl.com/ofertas, 28-11-2026) y sigue sin confirmar', () => {
    const m = esquemas.material.parse(leer('src/content/materiales/melamina-blanca.yml'))
    expect(m.formatos.map((f) => [f.grosor_mm, f.precio?.importe])).toEqual([[10, 29.99], [16, 34.99], [19, 39.99]])
    expect(m.confirmado).toBe(false)
  })
})

describe('ayudas de contenido', () => {
  const negocio: Negocio = esquemas.negocio.parse(leer('src/content/negocio/megasl.yml'))

  it('horario en una línea, agrupando días', () => {
    expect(horarioTexto(negocio.horario)).toBe('lunes a jueves, 9–13 y 16–19; viernes, 9–13 y 16–17')
  })

  it('sin confirmar, el WhatsApp no se usa y el horario no sale en los datos estructurados', () => {
    expect(negocioParaMensajes(negocio).whatsapp).toBeNull()
    const ld = jsonLdNegocio(negocio, 'https://www.megasl.com') as { '@graph': Record<string, unknown>[] }
    const nodo = ld['@graph'][0]
    expect(nodo['@type']).toEqual(['HardwareStore', 'HomeAndConstructionBusiness'])
    expect(nodo.telephone).toBe('+34915510262')
    expect(nodo.openingHoursSpecification).toBeUndefined()
    expect(nodo.aggregateRating).toBeUndefined()
    const confirmado = jsonLdNegocio({ ...negocio, horario_confirmado: true }, 'https://www.megasl.com') as { '@graph': Record<string, unknown>[] }
    expect((confirmado['@graph'][0].openingHoursSpecification as unknown[]).length).toBe(10)
  })

  it('el servidor solo usa reglas de cubrerradiador confirmadas', () => {
    const modelos = carpeta('cubrerradiadores').map((f) => esquemas.cubrerradiador.parse(leer(`src/content/cubrerradiadores/${f}`)))
    expect(Object.keys(reglasCubrerradiador(modelos))).toEqual(['serena'])
  })
})
