import { PLATFORMS } from './platforms/index.ts';
import { findSecret, Held } from './secrets.ts';
import type { PlatformId, Submission } from './types.ts';

/** A file already in the problem's folder. `sha` is its Git blob hash. */
export interface ExistingFile { name: string; sha: string }
export interface NewFile { path: string; content: string }
export type Plan = { duplicate: string } | { files: [NewFile, ...NewFile[]] };

// HackerRank has slugs such as bash-tutorials---lets-echo.
const SLUG = /^[a-z0-9][a-z0-9_-]*$/;
/** A CodeChef problem code, then its name: FLOW001-add-two-numbers. */
const CODECHEF_SLUG = /^[A-Z0-9][A-Z0-9_]*(-[a-z0-9]+)*$/;

/** The same on Codeforces: 2242A-bigrams. */
const CODEFORCES_SLUG = /^\d+[A-Z][A-Z0-9]*(-[a-z0-9]+)*$/;

/** What a repository kept for one site looked like before each site got its own folder. */
const ARCHIVE: Partial<Record<Submission['platform'], (path: string) => boolean>> = {
  leetcode: path => /^Solutions\/\d{4,}-/.test(path),
  codechef: path => /^Solutions\/[A-Z0-9]/.test(path),
  hackerrank: path => /^[^.][^/]*\/[^/]+\/[^/]+$/.test(path),
  gfg: path => /^[^.][^/]*\/[^/]+$/.test(path),
};

/** The repository a solution goes to. `shared` is true if other sites use it as well. */
export interface Target { repo: string; shared: boolean }

/**
 * Picks the folder that holds everything from the solution's site, such as LeetCode.
 * Empty for a repository named after one site that already has solutions at the top, so that archive isn't split in two.
 */
export function siteFolder({ platform }: Pick<Submission, 'platform'>, folders: string[], { repo, shared }: Target): string {
  const { name, looksLike } = PLATFORMS.find(p => p.id === platform) ?? { name: platform, looksLike: /$^/ };
  const existing = pick(folders.filter(f => !f.includes('/')), name);
  if (existing) return existing;
  const archive = !shared && looksLike.test(repo.split('/').at(-1)!) && folders.some(f => ARCHIVE[platform]?.(f));
  return archive ? '' : name;
}

/** The full path of a problem's folder. `site` comes from `siteFolder`. */
export function placeFor(s: Submission, folders: string[], site: string): string {
  if (!site) return problemFolder(s, folders);
  const inside = folders.filter(f => f.startsWith(`${site}/`)).map(f => f.slice(site.length + 1));
  return `${site}/${problemFolder(s, inside).replace(/^Solutions\//, '')}`;
}

/** A problem's folder within its site's, following `publish-solution` in leetcode-ops. `folders` lists the repository's folders. */
export function problemFolder(s: Submission, folders: string[] = []): string {
  if (!(s.platform === 'codechef' ? CODECHEF_SLUG : s.platform === 'codeforces' ? CODEFORCES_SLUG : SLUG).test(s.slug)) throw new Error(`Unexpected problem name: ${s.slug}`);
  switch (s.platform) {
    case 'leetcode':
      if (!Number.isInteger(s.number) || s.number! < 1) throw new Error(`${s.title} has no problem number`);
      return `Solutions/${String(s.number).padStart(4, '0')}-${s.slug}`;
    case 'codechef':
      return `Solutions/${s.slug}`;
    case 'hackerrank':
      return categoryFolder(s, folders);
    case 'gfg':
      return topicFolder(s, folders);
    case 'codeforces':
    case 'hackerearth':
      return s.slug;
  }
}

/** Compares names the way a person would: "Linux_Shell" is "Linux Shell", and "CPP" is "C++". */
const loose = (name: string) => name.toLowerCase().replace(/\+/g, 'p').replace(/[^a-z0-9]/g, '');

/** The exact name, or else one that only differs in spacing or case. */
const pick = (names: string[], want: string) => names.find(n => n === want) ?? names.find(n => loose(n) === loose(want));

function folderName(name: string): string {
  const clean = name.replace(/\+/g, 'P').replace(/[^A-Za-z0-9 _()-]/g, '').trim();
  if (!/^[A-Za-z0-9]/.test(clean)) throw new Error(`Unexpected category: ${name}`);
  return clean;
}

/** GeeksforGeeks ends most slugs with an ID, as in adding-one2529. Folders leave it out. */
export const withoutId = (slug: string) => slug.replace(/(?:-*\d{3,})+$/, '') || slug;

function topicFolder(s: Submission, folders: string[]): string {
  const paths = folders.map(f => f.split('/'));
  const topics = s.topics.map(folderName);
  const problems = paths.filter(p => p.length === 2);
  // Some folders also dropped a short ending, so for-loop-2 can be in for-loop. The README tells such problems apart.
  const names = [s.slug, withoutId(s.slug), s.slug.replace(/-\d{1,2}$/, '')];
  const found = names.flatMap(name => problems.filter(p => p[1] === name));
  const best = found.find(p => topics.some(t => loose(t) === loose(p[0]!))) ?? found[0];
  if (best) return best.join('/');
  const tops = paths.filter(p => p.length === 1).map(p => p[0]!);
  const topic = topics.map(t => pick(tops, t)).find(Boolean) ?? topics[0]?.replaceAll(' ', '_') ?? 'Other';
  return `${topic}/${withoutId(s.slug)}`;
}

/** True if a GeeksforGeeks folder's README links to another problem whose slug differs only by its ID. */
export function belongsToAnother(s: Submission, readmeText: string): boolean {
  const linked = /geeksforgeeks\.org\/problems\/([\w-]+)/.exec(readmeText)?.[1];
  return !!linked && linked !== s.slug;
}

function categoryFolder(s: Submission, folders: string[]): string {
  const paths = folders.map(f => f.split('/'));
  const existing = paths.find(p => p.length === 3 && p[2] === s.slug);
  if (existing) return existing.join('/');

  const [track, domain] = (s.category ?? []).map(folderName);
  if (!track || !domain) throw new Error(`${s.title} has no category`);
  const trackFolder = pick(paths.filter(p => p.length === 1).map(p => p[0]!), track) ?? track;
  const domainFolder = pick(paths.filter(p => p.length === 2 && p[0] === trackFolder).map(p => p[1]!), domain) ?? domain;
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

/** Which of a site's solved problems already have a solution in the repository. `list` has all of them, by the names the site uses, `paths` every file. */
export function alreadyThere(platform: PlatformId, list: string[], paths: string[], target: Target): Set<string> {
  const folders = new Set(paths.flatMap(p => p.split('/').slice(0, -1).map((_, i, parts) => parts.slice(0, i + 1).join('/'))));
  const site = siteFolder({ platform }, [...folders], target);
  const names = new Set<string>();
  for (const path of paths) {
    if (site && !path.startsWith(`${site}/`)) continue;
    const [file, folder] = path.split('/').reverse();
    // A folder with only notes in it has no solution yet.
    if (!folder || !file!.startsWith(folder) || !/^(?:_\d+)?\.[^.]+$/.test(file!.slice(folder.length))) continue;
    names.add(platform === 'leetcode' ? folder.replace(/^\d{4,}-/, '') : platform === 'codechef' || platform === 'codeforces' ? folder.split('-')[0]! : folder);
  }
  if (platform !== 'gfg') return new Set(list.filter(p => names.has(p)));
  // Folders leave out the ID that tells GeeksforGeeks problems with one name apart. Those are read again, to be safe.
  const sharing = new Map<string, number>();
  for (const p of list) sharing.set(withoutId(p), (sharing.get(withoutId(p)) ?? 0) + 1);
  return new Set(list.filter(p => names.has(sharing.get(withoutId(p)) === 1 ? withoutId(p) : p) || (p !== withoutId(p) && names.has(p))));
}

/** Decides which files to add. Existing files are never changed. Every file on its way to GitHub passes through here, so this is where secrets are stopped. */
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
  for (const { path, content } of files) {
    const secret = findSecret(content) ?? findSecret(path);
    if (secret) throw new Held(`It looks like it has ${secret}.`);
  }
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
