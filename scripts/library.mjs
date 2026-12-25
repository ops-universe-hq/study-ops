// Reads the problem folders under solutions/. Shared by check-library.mjs and the website's build.
import { readdirSync, readFileSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';

export const root = join(dirname(fileURLToPath(import.meta.url)), '..', 'solutions');
export const json = path => JSON.parse(readFileSync(path, 'utf8'));
export const folders = path => readdirSync(path, { withFileTypes: true }).filter(e => e.isDirectory()).map(e => e.name).sort();
const FIELDS = ['title', 'platform', 'number', 'difficulty', 'topics', 'pattern', 'time', 'space', 'url', 'synonyms', 'related', 'solutions', 'wanted', 'draft'];

const unquote = v => (v.startsWith('"') ? JSON.parse(v) : v);
const list = v => { const s = v.replace(/^\[|\]$/g, '').trim(); return s ? s.match(/"(?:[^"\\]|\\.)*"|[^,]+/g).map(x => unquote(x.trim())).filter(Boolean) : []; };

// Splits a problem's README.md into the details between its --- lines and the text below them.
export function readDetails(text) {
  const block = /^---\n([\s\S]*?)\n---\n/.exec(text);
  if (!block) throw new Error('README.md must start with details between --- lines');
  const details = {}, body = text.slice(block[0].length);
  for (const line of block[1].split('\n')) {
    const item = /^ {2}- \{ (.*) \}$/.exec(line);
    if (item && details.solutions) { details.solutions.push(Object.fromEntries(item[1].split(', ').map(x => x.split(': ')))); continue; }
    const field = /^(\w+):(?: (.*))?$/.exec(line);
    if (!field || !FIELDS.includes(field[1])) throw new Error(`Unexpected line in the details: ${line}`);
    const [, key, value = ''] = field;
    details[key] = key === 'solutions' ? [] : value.startsWith('[') ? list(value) : unquote(value);
  }
  return { details, body };
}
