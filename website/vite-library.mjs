// Vite plugin: serves the problems in solutions/ to the site.
//   virtual:library                  every problem's details, for lists, filters and search
//   virtual:library/<platform>/<n>   write-ups and code for 50 problems, loaded when one of them is opened
import { readFileSync } from 'node:fs';
import { extname, join } from 'node:path';
import { folders, readDetails, root } from '../scripts/library.mjs';

const ID = 'virtual:library', PER_PART = 50;

function readLibrary() {
  const problems = [], parts = {};
  for (const platform of folders(root)) {
    folders(join(root, platform)).forEach((name, i) => {
      const dir = join(root, platform, name);
      const { details: d, body } = readDetails(readFileSync(join(dir, 'README.md'), 'utf8'));
      const id = `p-${platform}-${d.number ? name.replace(/^\d+-/, '') : name}`;
      const part = `${platform}/${Math.floor(i / PER_PART)}`;
      const solutions = (d.solutions ?? []).map(s => ({
        lang: extname(s.file).slice(1), author: s.author, origin: s.origin, code: readFileSync(join(dir, s.file), 'utf8').trimEnd(),
      }));
      // The summary is on the cards too, so it goes with the details; the rest of the text stays with the code.
      const [, summary = '', rest = body] = /^\s*## Summary\n\n([\s\S]*?)(?=\n## |$(?![\s\S]))([\s\S]*)/.exec(body) ?? [];
      problems.push({
        id, platform, num: d.number ? Number(d.number) : null, title: d.title, diff: d.difficulty, topics: d.topics,
        pattern: d.pattern, time: d.time, space: d.space, langs: [...new Set(solutions.map(s => s.lang))],
        summary: summary.trim().replace(/\s*\n\s*/g, ' ') || undefined, url: d.url, synonyms: d.synonyms?.length ? d.synonyms : undefined,
        wanted: d.wanted === 'true' || undefined, part,
      });
      (parts[part] ??= {})[id] = { text: rest.trim(), solutions };
    });
  }
  return { problems, parts };
}

const asModule = value => `JSON.parse(${JSON.stringify(JSON.stringify(value))})`; // parses faster than a large object literal

export default function library() {
  let data;
  return {
    name: 'study-ops-library',
    buildStart() { data = undefined; },
    resolveId: id => (id === ID || id.startsWith(`${ID}/`) ? `\0${id}` : undefined),
    load(id) {
      if (!id.startsWith(`\0${ID}`)) return;
      data ??= readLibrary();
      if (id !== `\0${ID}`) return `export default ${asModule(data.parts[id.slice(ID.length + 2)])}`;
      const loaders = Object.keys(data.parts).map(p => `${JSON.stringify(p)}: () => import(${JSON.stringify(`${ID}/${p}`)})`);
      return `export const PROBLEMS = ${asModule(data.problems)};\nexport const PARTS = { ${loaders.join(', ')} };`;
    },
    // While developing, a change in solutions/ reloads the page.
    configureServer(server) {
      server.watcher.add(root);
      server.watcher.on('all', (_, file) => {
        if (!file.startsWith(root)) return;
        data = undefined;
        for (const [id, m] of server.moduleGraph.idToModuleMap) if (id.startsWith(`\0${ID}`)) server.moduleGraph.invalidateModule(m);
        server.ws.send({ type: 'full-reload' });
      });
    },
  };
}
