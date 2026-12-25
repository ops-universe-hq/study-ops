import { defineConfig, type Plugin } from 'vite';
import react from '@vitejs/plugin-react';
import live from './src/data/live.json';

// A stylesheet in <head> keeps the page blank until it has downloaded. After the splash screen it doesn't,
// and the app still waits for it before starting.
const splashFirst: Plugin = {
  name: 'splash-first',
  apply: 'build',
  transformIndexHtml: { order: 'post', handler: html => {
    const css = html.match(/ *<link rel="stylesheet"[^>]*>\n?/g) ?? [];
    return css.reduce((h, l) => h.replace(l, ''), html).replace('</body>', () => `${css.join('')}</body>`);
  } },
};

// The address comes from src/data/live.json.
export default defineConfig(({ isSsrBuild, isPreview }) => ({
  plugins: [react(), splashFirst],
  base: new URL(live.url).pathname,
  appType: isPreview ? 'mpa' : 'spa', // the preview serves only the pages that were built, as GitHub Pages does
  json: { stringify: true }, // faster to load than a big object literal
  // The problem list gets its own file, so a design change doesn't make visitors download it again.
  build: isSsrBuild ? { copyPublicDir: false } : { rollupOptions: { output: { manualChunks: id => (id.includes('/generated/problems.json') ? 'problems' : undefined) } } },
}));
