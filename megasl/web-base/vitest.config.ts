// Tests del back (npm test). Sin Astro: la lógica vive en src/lib y no usa módulos virtuales.
import { defineConfig } from 'vitest/config'

export default defineConfig({
  test: {
    include: ['tests/**/*.test.ts'],
    environment: 'node',
    testTimeout: 20_000,
  },
})
