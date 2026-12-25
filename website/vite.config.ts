import { defineConfig } from 'vite';
import react from '@vitejs/plugin-react';
import library from './vite-library.mjs';

// The site is served from https://ops-universe-hq.github.io/study-ops/ on GitHub Pages.
export default defineConfig({
  plugins: [react(), library()],
  base: '/study-ops/',
});
