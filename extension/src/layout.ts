import type { Submission } from './types.ts';

/** A file already in the problem's folder. `sha` is its Git blob hash. */
export interface ExistingFile { name: string; sha: string }
export interface NewFile { path: string; content: string }
export type Plan = { duplicate: string } | { files: [NewFile, ...NewFile[]] };

// HackerRank has slugs such as bash-tutorials---lets-echo.
const SLUG = /^[a-z0-9][a-z0-9_-]*$/;

/** True for platforms whose folder depends on the folders the repository already has. */
export const needsFolders = (s: Submission) => s.platform === 'hackerrank';

/** The folder for a problem, following `publish-solution` in leetcode-ops. `folders` lists the repository's folders. */
export function problemFolder(s: Submission, folders: string[] = []): string {
  if (!SLUG.test(s.slug)) throw new Error(`Unexpected problem name: ${s.slug}`);
  switch (s.platform) {
    case 'leetcode':
      if (!Number.isInteger(s.number) || s.number! < 1) throw new Error(`${s.title} has no problem number`);
      return `Solutions/${String(s.number).padStart(4, '0')}-${s.slug}`;
    case 'hackerrank':
      return categoryFolder(s, folders);
    default:
      throw new Error(`Syncing from ${s.platform} is not supported yet`);
  }
}

/** Compares names the way a person would: "Linux_Shell" is "Linux Shell", and "CPP" is "C++". */
const loose = (name: string) => name.toLowerCase().replace(/\+/g, 'p').replace(/[^a-z0-9]/g, '');

function categoryFolder(s: Submission, folders: string[]): string {
  const paths = folders.map(f => f.split('/'));
  const existing = paths.find(p => p.length === 3 && p[2] === s.slug);
  if (existing) return existing.join('/');

  const [track, domain] = (s.category ?? []).map(name => {
    const clean = name.replace(/\+/g, 'P').replace(/[^A-Za-z0-9 _()-]/g, '').trim();
    if (!/^[A-Za-z0-9]/.test(clean)) throw new Error(`Unexpected category: ${name}`);
    return clean;
  });
  if (!track || !domain) throw new Error(`${s.title} has no category`);
  // Prefer the exact name, then one that only differs in spacing or case.
  const pick = (names: string[], want: string) => names.find(n => n === want) ?? names.find(n => loose(n) === loose(want)) ?? want;
  const trackFolder = pick(paths.filter(p => p.length === 1).map(p => p[0]!), track);
  const domainFolder = pick(paths.filter(p => p.length === 2 && p[0] === trackFolder).map(p => p[1]!), domain);
  return `${trackFolder}/${domainFolder}/${s.slug}`;
}

/** The hash Git gives a file, so code can be compared with a folder listing without downloading it. */
export async function blobSha(content: string): Promise<string> {
  const body = new TextEncoder().encode(content);
  const header = new TextEncoder().encode(`blob ${body.length}\0`);
  const bytes = new Uint8Array(header.length + body.length);
  bytes.set(header);
  bytes.set(body, header.length);
  const digest = await crypto.subtle.digest('SHA-1', bytes);
  return Array.from(new Uint8Array(digest), b => b.toString(16).padStart(2, '0')).join('');
}

/** Decides which files to add. Existing files are never changed. */
export async function planFiles(s: Submission, folder: string, existing: ExistingFile[]): Promise<Plan> {
  if (!/^[a-z0-9]+$/.test(s.extension)) throw new Error(`Unexpected file type: ${s.extension}`);
  const base = folder.slice(folder.lastIndexOf('/') + 1);
  const sha = await blobSha(s.code);
  let last = 0;
  for (const file of existing) {
    if (!file.name.startsWith(base)) continue;
    const match = /^(?:_([0-9]+))?\.([^.]+)$/.exec(file.name.slice(base.length));
    if (!match) continue;
    if (match[2]!.toLowerCase() === s.extension && file.sha === sha) return { duplicate: `${folder}/${file.name}` };
    last = Math.max(last, Number(match[1] ?? 1));
  }
  const files: [NewFile, ...NewFile[]] = [{ path: `${folder}/${base}_${last + 1}.${s.extension}`, content: s.code }];
  if (!existing.some(f => f.name.toLowerCase() === 'readme.md')) files.push({ path: `${folder}/README.md`, content: readme(s) });
  return { files };
}

export function readme(s: Submission): string {
  const heading = s.number === null ? s.title : `${s.number}. ${s.title}`;
  const facts = s.category ? [`**Domain:** ${s.category[0]}`, `**Subdomain:** ${s.category[1]}`] : [];
  if (s.difficulty) facts.push(`**Difficulty:** ${s.difficulty}`);
  if (s.topics.length) facts.push(`**Topics:** ${s.topics.join(', ')}`);
  return `## [${heading}](${s.url})\n\n${facts.join('  \n')}\n`;
}

export const commitMessage = (s: Submission) => `Add accepted solution for ${s.title}`;
