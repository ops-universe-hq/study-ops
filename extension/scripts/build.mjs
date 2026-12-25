import { cp, mkdir, readFile, rm, writeFile } from 'node:fs/promises';
import { build } from 'esbuild';
import { manifest } from './manifest.mjs';

process.chdir(new URL('..', import.meta.url).pathname);
const { version } = JSON.parse(await readFile('package.json', 'utf8'));
// Both values are public, not secrets. Without them, only access tokens are offered.
const app = JSON.parse(await readFile('github-app.json', 'utf8'));
const clientId = process.env.STUDY_OPS_GITHUB_CLIENT_ID ?? app.clientId;
const slug = process.env.STUDY_OPS_GITHUB_APP_SLUG ?? app.slug;
// The browser tests build elsewhere, so they never replace a copy you have loaded.
const dist = process.env.STUDY_OPS_OUT ?? 'dist';

for (const browser of ['chrome', 'firefox']) {
  const out = `${dist}/${browser}`;
  await rm(out, { recursive: true, force: true });
  await mkdir(out, { recursive: true });
  await build({
    entryPoints: ['src/background.ts', 'src/content.ts', 'src/pages/options.ts', 'src/pages/popup.ts'],
    outdir: out,
    entryNames: '[name]',
    bundle: true,
    format: 'iife',
    target: browser === 'chrome' ? 'chrome123' : 'firefox140',
    define: { GITHUB_CLIENT_ID: JSON.stringify(clientId), GITHUB_APP_SLUG: JSON.stringify(slug) },
    logLevel: 'warning',
  });
  await cp('public', out, { recursive: true });
  for (const file of ['options.html', 'popup.html', 'page.css']) await cp(`src/pages/${file}`, `${out}/${file}`);
  await writeFile(`${out}/manifest.json`, JSON.stringify(manifest(browser, { version, clientId }), null, 2) + '\n');
  console.log(`Built ${out}`);
}
