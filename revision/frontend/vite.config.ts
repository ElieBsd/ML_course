import { execSync } from 'node:child_process'
import tailwindcss from '@tailwindcss/vite'
import react from '@vitejs/plugin-react'
import { defineConfig } from 'vite'
import { VitePWA } from 'vite-plugin-pwa'

const backend = 'http://127.0.0.1:8433'

// Identity of this UI build: baked into the bundle and written to dist/version.json, which the server reports via
// /api/version. A client whose baked id differs from the served one runs a stale (service-worker cached) bundle.
function gitCommit(): string {
  try {
    return execSync('git rev-parse --short=7 HEAD', { stdio: ['ignore', 'pipe', 'ignore'] }).toString().trim()
  } catch {
    return 'nogit'
  }
}
const builtAt = new Date().toISOString().slice(0, 19) + 'Z'
const UI_BUILD = { id: `${gitCommit()}-${builtAt.replace(/[-:]/g, '')}`, commit: gitCommit(), built_at: builtAt }

export default defineConfig(({ command }) => ({
  define: {
    __UI_BUILD__: JSON.stringify(command === 'build' ? UI_BUILD : { id: 'dev', commit: 'dev', built_at: builtAt }),
  },
  plugins: [
    react(),
    {
      name: 'ui-version-file',
      apply: 'build',
      generateBundle() {
        this.emitFile({ type: 'asset', fileName: 'version.json', source: JSON.stringify(UI_BUILD) })
      },
    },
    tailwindcss(),
    VitePWA({
      registerType: 'autoUpdate',
      injectRegister: false, // registered in src/main.tsx
      includeAssets: ['favicon.svg', 'apple-touch-icon.png'],
      manifest: {
        name: 'CS-433 Review',
        short_name: 'CS-433',
        description: 'Spaced-repetition revision for EPFL CS-433 Machine Learning',
        theme_color: '#4f46e5',
        background_color: '#f8fafc',
        display: 'standalone',
        start_url: '/',
        icons: [
          { src: 'pwa-192.png', sizes: '192x192', type: 'image/png' },
          { src: 'pwa-512.png', sizes: '512x512', type: 'image/png' },
          { src: 'pwa-maskable-512.png', sizes: '512x512', type: 'image/png', purpose: 'maskable' },
        ],
      },
      workbox: {
        // App shell only: the API, PDFs and page renders are network-only.
        // activate a new deploy immediately (even from clients running an older register script)
        skipWaiting: true,
        clientsClaim: true,
        cleanupOutdatedCaches: true,
        globPatterns: ['**/*.{js,css,html,svg,png,woff2}'],
        navigateFallbackDenylist: [/^\/api\//, /^\/files\//, /^\/content-img\//],
        runtimeCaching: [],
      },
    }),
  ],
  server: {
    port: 5173,
    proxy: {
      '/api': backend,
      '/files': backend,
      '/content-img': backend,
    },
  },
}))
