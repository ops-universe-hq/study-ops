import { rmSync } from 'node:fs';
import { fileURLToPath } from 'node:url';
import { defineConfig } from 'vite';
import react from '@vitejs/plugin-react';

const path = (p: string) => fileURLToPath(new URL(p, import.meta.url));

export default defineConfig({
  // The website's public API (thousands of files) and share picture are no use in the app, so they stay out of the installers.
  plugins: [react(), { name: 'website-only', apply: 'build', closeBundle: () => ['dist/api', 'dist/og.png'].forEach(p => rmSync(path(p), { recursive: true, force: true })) }],
  resolve: {
    alias: [
      { find: '@site', replacement: path('../website/src') },
      // The website's problem list, or a newer one the user downloaded.
      { find: /^\.\/generated\/problems\.json$/, replacement: path('src/rows.ts') },
      // Moving between the website's pages, which the app opens in the browser instead.
      { find: /^\.\.\/lib\/navigate$/, replacement: path('src/website.ts') },
    ],
    // Shared website files must use this app's packages, not website/node_modules (a second React would break hooks).
    dedupe: ['react', 'react-dom', 'highlight.js', 'simple-icons'],
  },
  publicDir: path('../website/public'), // each problem's code, made by `npm run data`
  json: { stringify: true }, // faster to load than a big object literal
  clearScreen: false,
  server: {
    port: 1430, // matches devUrl in tauri.conf.json
    strictPort: true,
    fs: { allow: [path('.'), path('../website/src')] },
    watch: { ignored: ['**/src-tauri/**'] },
  },
  build: { target: ['safari15', 'chrome105'] }, // WKWebView on macOS 12+, WebView2 on Windows
});
