import react from '@vitejs/plugin-react'
import tailwindcss from '@tailwindcss/vite'
import { defineConfig } from 'vite'
import path from 'node:path'

// O painel é gerado para ../admin (servido pelo GitHub Pages em /admin/).
// O stock vem de ../data/loja-alto-mae.json, o mesmo ficheiro da loja do site.
export default defineConfig({
  base: './',
  plugins: [react(), tailwindcss()],
  resolve: {
    alias: {
      '@stock': path.resolve(__dirname, '../data/loja-alto-mae.json'),
      '@': path.resolve(__dirname, 'src'),
    },
  },
  build: { outDir: '../admin', emptyOutDir: true, chunkSizeWarningLimit: 1200 },
})
