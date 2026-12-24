import type { Submission } from './types.ts';

/** A file already in the problem's folder. `sha` is its Git blob hash. */
export interface ExistingFile { name: string; sha: string }
export interface NewFile { path: string; content: string }
export type Plan = { duplicate: string } | { files: [NewFile, ...NewFile[]] };

const SLUG = /^[a-z0-9]+(?:-[a-z0-9]+)*$/;

/** The folder for a problem, following `publish-solution` in leetcode-ops. */
export function problemFolder(s: Submission): string {
  if (!SLUG.test(s.slug)) throw new Error(`Unexpected problem name: ${s.slug}`);
  switch (s.platform) {
    case 'leetcode':
      if (!Number.isInteger(s.number) || s.number! < 1) throw new Error(`${s.title} has no problem number`);
      return `Solutions/${String(s.number).padStart(4, '0')}-${s.slug}`;
    default:
      throw new Error(`Syncing from ${s.platform} is not supported yet`);
  }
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
export async function planFiles(s: Submission, existing: ExistingFile[]): Promise<Plan> {
  if (!/^[a-z0-9]+$/.test(s.extension)) throw new Error(`Unexpected file type: ${s.extension}`);
  const folder = problemFolder(s);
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
  const facts = [`**Difficulty:** ${s.difficulty}`];
  if (s.topics.length) facts.push(`**Topics:** ${s.topics.join(', ')}`);
  return `## [${heading}](${s.url})\n\n${facts.join('  \n')}\n`;
}

export const commitMessage = (s: Submission) => `Add accepted solution for ${s.title}`;
