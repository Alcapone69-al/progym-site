import react from '@vitejs/plugin-react'
import tailwindcss from '@tailwindcss/vite'
import { defineConfig, type Plugin } from 'vite'
import path from 'node:path'

// PT: npx vite build            -> ../admin      (/admin/)
// EN: ADMIN_LANG=en npx vite build -> ../en/admin (/en/admin/), using src/generated/corbel.en.tsx made by tools/en.py
// Stock comes from ../data/loja-alto-mae.json, the same file as the website shop.
const EN = process.env.ADMIN_LANG === 'en'

const htmlLang = (): Plugin => ({
  name: 'admin-lang',
  transformIndexHtml: (html) =>
    EN
      ? html.replace('<html lang="pt">', '<html lang="en">')
          .replace('Painel da loja | Pro Gym (pré-visualização)', 'Shop dashboard | Pro Gym (preview)')
      : html,
})

export default defineConfig({
  base: './',
  plugins: [react(), tailwindcss(), htmlLang()],
  resolve: {
    alias: [
      { find: '@stock', replacement: path.resolve(__dirname, '../data/loja-alto-mae.json') },
      ...(EN ? [{ find: '@/components/ui/corbel-sales-dashboard', replacement: path.resolve(__dirname, 'src/generated/corbel.en.tsx') }] : []),
      { find: '@', replacement: path.resolve(__dirname, 'src') },
    ],
  },
  build: { outDir: EN ? '../en/admin' : '../admin', emptyOutDir: true, chunkSizeWarningLimit: 1200 },
})
