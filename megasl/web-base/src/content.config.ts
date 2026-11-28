// Colecciones de contenido que edita el negocio desde el panel (/admin/, Sveltia CMS).
// Cada fichero YAML de src/content/<colección>/ es una entrada. Los campos de public/admin/config.yml
// reflejan estos esquemas: si cambias uno, cambia el otro (lo comprueba tests/contenido.test.ts).
// Regla de datos: solo lo verificado de negocio.md; lo dudoso lleva `confirmado: false` y el front no lo
// publica como dato firme (precios en JSON-LD, horario en openingHours…).
import { defineCollection } from 'astro:content'
import { glob } from 'astro/loaders'
import { esquemas } from './lib/contenido-esquemas'

const yml = (carpeta: string) => glob({ pattern: '*.yml', base: `./src/content/${carpeta}` })

export const collections = {
  negocio: defineCollection({ loader: yml('negocio'), schema: esquemas.negocio }),
  textos: defineCollection({ loader: yml('textos'), schema: esquemas.textos }),
  productos: defineCollection({ loader: yml('productos'), schema: esquemas.producto }),
  materiales: defineCollection({ loader: yml('materiales'), schema: esquemas.material }),
  cubrerradiadores: defineCollection({ loader: yml('cubrerradiadores'), schema: esquemas.cubrerradiador }),
}
