// Runs last in the build: writes every page to dist/ as finished HTML with its own title, description, canonical
// address and share card, so search engines and link previews can read it. Also writes 404.html and sitemap.xml.
import { mkdirSync, readFileSync, rmSync, writeFileSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';
import { LIVE, PATHS, render } from '../.ssr/entry-server.js';

const SITE = join(dirname(fileURLToPath(import.meta.url)), '..'), DIST = join(SITE, 'dist');
const template = readFileSync(join(DIST, 'index.html'), 'utf8');
const esc = s => s.replace(/&/g, '&amp;').replace(/"/g, '&quot;').replace(/</g, '&lt;').replace(/>/g, '&gt;');
const json = x => JSON.stringify(x).replace(/</g, '\\u003c'); // a "</script>" in someone's solution can't end the tag
const read = id => JSON.parse(readFileSync(join(DIST, 'code', `${id}.json`), 'utf8'));

function page(path) {
  const { meta: m, html, own } = render(path, read), missing = path === '404.html', url = esc(LIVE + m.path);
  const head = [
    `<title>${esc(m.title)}</title>`,
    `<meta name="description" content="${esc(m.description)}" />`,
    `<meta name="robots" content="${m.index ? 'index' : 'noindex'}, follow" />`,
    ...(missing ? [] : [
      `<link rel="canonical" href="${url}" />`,
      '<meta property="og:type" content="website" />', '<meta property="og:site_name" content="study-ops" />',
      `<meta property="og:title" content="${esc(m.title)}" />`, `<meta property="og:description" content="${esc(m.description)}" />`,
      `<meta property="og:url" content="${url}" />`, `<meta property="og:image" content="${LIVE}og.png" />`,
      '<meta property="og:image:width" content="1200" />', '<meta property="og:image:height" content="630" />',
      '<meta property="og:image:alt" content="study-ops: solutions for coding problems, free and open source" />',
      '<meta name="twitter:card" content="summary_large_image" />',
    ]),
    ...(m.ld ? [`<script type="application/ld+json">${json(m.ld)}</script>`] : []),
  ].join('\n    ');
  const data = own ? `<script type="application/json" id="solution" data-id="${own.id}">${json(own.file)}</script>` : '';
  const out = join(DIST, missing ? path : join(path, 'index.html'));
  mkdirSync(dirname(out), { recursive: true });
  // Functions, so a "$&" in someone's code isn't taken for a replacement pattern.
  writeFileSync(out, template.replace(/<!--head-->[\s\S]*<!--\/head-->/, () => head).replace('<div id="root"><!--app--></div>', () => `<div id="root">${html}</div>${data}`));
  return { ...m, url };
}

for (const mark of ['<!--head-->', '<div id="root"><!--app--></div>']) if (!template.includes(mark)) throw new Error(`index.html has lost ${mark}`);
const pages = PATHS.map(page), listed = pages.filter(p => p.index);
page('404.html');
writeFileSync(join(DIST, 'sitemap.xml'), `<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n${listed.map(p => `  <url><loc>${p.url}</loc></url>`).join('\n')}\n</urlset>\n`);
rmSync(join(SITE, '.ssr'), { recursive: true, force: true });

const same = listed.length - new Set(listed.map(p => p.title)).size;
if (same) console.warn(`${same} pages for search engines share a title with another`);
console.log(`${pages.length} pages built, ${listed.length} of them for search engines`);
