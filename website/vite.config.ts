import { defineConfig } from 'vite';
import react from '@vitejs/plugin-react';

// The site is served from https://ops-universe-hq.github.io/study-ops/ on GitHub Pages.
export default defineConfig({
  plugins: [react()],
  base: '/study-ops/',
  json: { stringify: true }, // faster to load than a big object literal
  // The problem list gets its own file, so a design change doesn't make visitors download it again.
  build: { rollupOptions: { output: { manualChunks: id => (id.includes('/generated/problems.json') ? 'problems' : undefined) } } },
});
