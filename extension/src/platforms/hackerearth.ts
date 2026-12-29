import type { Detector, Submission } from '../types.ts';
import { extensionFor } from './languages.ts';
import { pageReader, unescape, type Reader } from './read.ts';

const ORIGIN = 'https://www.hackerearth.com';

/** A problem's address: /practice/…/practice-problems/algorithm/<slug>/ or /problem/algorithm/<slug>/. Challenges start with /challenges/. */
const PROBLEM = /^\/(?:practice\/(?:[^/]+\/)+practice-problems|problem)\/([a-z-]+)\/([\w-]+)\/?$/;
export interface Place { type: string; slug: string }
export function placeOf(path: string): Place | null {
  const [, type, slug] = PROBLEM.exec(path) ?? [];
  return type && slug ? { type, slug } : null;
}

export interface Problem { title?: string; redirect_url?: string; problem_data?: { tags?: string; level?: string } }
interface Verdict { aggregated_data?: { result?: string | null; lang?: string } }

const LEVEL: Record<string, string> = { E: 'Easy', M: 'Medium', H: 'Hard' };
// HackerEarth's tags also hold the level and notes for its own staff.
const NOT_TOPICS = new Set(['approved', 'ready', 'recruit', 'open', 'easy', 'easy-medium', 'medium', 'medium-hard', 'hard', 'very-easy', 'very easy']);

/** `waitMs` is only changed by tests. */
export function hackerearth(waitMs = 3000): Detector {
  // Where each submission was made. The page changes problems without reloading.
  const places = new Map<string, Place>();
  return {
    id: 'hackerearth',

    match(request, page) {
      // The page sends this once, when the verdict to a submit is in. Only practice pages count: challenge answers must not be published.
      const id = request.origin === ORIGIN && /^\/AJAX\/tracelog\/submission\/(\d+)\/state\/120\/$/.exec(request.pathname)?.[1];
      const place = placeOf(page.pathname);
      if (!id || !place) return null;
      if (!places.has(id)) places.set(id, place);
      return id;
    },

    async resolve(id) {
      const reader = pageReader('HackerEarth', waitMs);
      const verdict = (await reader.json<Verdict>(`${ORIGIN}/response/submission-json/${id}/AJAX/`))?.aggregated_data;
      if (!verdict?.result) throw new Error('HackerEarth did not return the verdict');
      // Anything else is wrong or partly right.
      return verdict.result === 'AC' ? read(reader, id, places.get(id)!, verdict.lang) : null;
    },
  };
}

export async function read(reader: Reader, id: string, place: Place, language?: string): Promise<Submission> {
  const problem = await reader.json<Problem>(`${ORIGIN}/api/community/problems/${place.type}/${place.slug}/`);
  if (!problem?.title) throw new Error('HackerEarth did not return the problem');
  const html = await reader.text(`${ORIGIN}/submission/${id}/`, page => page.includes('submission-container'));
  return toSubmission(id, codeFrom(html), place, problem, language);
}

/** The code on a submission's own page. Anything but exactly one code box is refused, so nothing else is ever saved as a solution. */
export function codeFrom(html: string): string {
  const box = /class="submission-container[\s\S]*?<!-- submission-container -->/.exec(html)?.[0] ?? '';
  if (box.includes('locked-editorial')) throw new Error('HackerEarth is hiding the code. Sign in to the account that solved it.');
  const found = [...box.matchAll(/<(pre|textarea)\b[^>]*>([\s\S]*?)<\/\1>/g)].map(m => m[2]!.replace(/<\/?(?:span|code)\b[^>]*>/g, ''));
  if (found.length !== 1 || /<\w/.test(found[0]!) || !found[0]!.trim()) throw new Error('HackerEarth did not return the accepted code');
  return unescape(found[0]!);
}

export function toSubmission(id: string, code: string, { type, slug }: Place, problem: Problem, language?: string): Submission {
  const { tags = '', level = '' } = problem.problem_data ?? {};
  return {
    platform: 'hackerearth',
    id,
    number: null,
    slug: slug.toLowerCase(),
    title: problem.title!.trim(),
    url: ORIGIN + (problem.redirect_url && placeOf(problem.redirect_url) ? problem.redirect_url : `/problem/${type}/${slug}/`),
    difficulty: LEVEL[level] ?? '',
    topics: tags.split(',').map(t => t.trim()).filter(t => t && !NOT_TOPICS.has(t.toLowerCase())),
    extension: extensionFor('HackerEarth', language),
    code,
  };
}

/** One line of a user's list of submissions, which only comes as HTML. */
export interface Row extends Place { id: string; at: number; language: string; accepted: boolean }
export function rowsOf(html: string): Row[] {
  return html.split(/<tr\b/).flatMap(row => {
    const id = /id="submission-row-(\d+)"/.exec(row)?.[1];
    const place = [...row.matchAll(/href="([^"]+)"/g)].map(m => placeOf(m[1]!)).find(Boolean);
    // Challenge problems have another kind of link, and are left out.
    return id && place ? [{
      id, ...place,
      at: Number(/data-livestamp="(\d+)"/.exec(row)?.[1] ?? 0) * 1000,
      language: unescape(/<td class="medium-col">\s*([^<>]*[A-Za-z][^<>]*?)\s*<\/td>/.exec(row)?.[1] ?? ''),
      // A partly right answer has a tick too, but says "Partially Solved".
      accepted: /title="Solution Accepted\b/.test(row),
    }] : [];
  });
}
