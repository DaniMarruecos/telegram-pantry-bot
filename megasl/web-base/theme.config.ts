import { defineThemeConfig } from '@utils/defineThemeConfig'

// Configuración de tema de la plantilla (Accessible Astro Starter), adaptada a MEGA.
export default defineThemeConfig({
  name: 'MEGA · Maderas Eugenio García',
  id: 'mega-web',
  logo: null,
  seo: {
    title: 'MEGA · Maderas Eugenio García',
    description:
      'Almacén de carpintería y taller en Puente de Vallecas desde 1989: corte, canteado y mecanizado de tableros, y carpintería a medida con instalación en la Comunidad de Madrid.',
    author: 'Maderas Eugenio García SL',
    image: null,
  },
  colors: {
    primary: '#2c6a64', // verde azulado de su web actual, oscurecido para contraste
    secondary: '#2c6a64',
    neutral: '#bfc3bc', // gris de tablero con un punto cálido
    outline: '#d4470c', // naranja de canto para el foco del teclado
  },
  navigation: {
    darkmode: false,
    items: [
      { type: 'link', label: 'Corte y canteado', href: '#taller' },
      { type: 'link', label: 'Presupuesto', href: '#presupuesto' },
      { type: 'link', label: 'Carpintería a medida', href: '#medida' },
      { type: 'link', label: 'Materiales', href: '#materiales' },
      { type: 'link', label: 'Contacto', href: '#contacto' },
    ],
  },
  socials: [],
})
