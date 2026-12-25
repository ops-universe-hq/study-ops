import type { Detector, Submission } from '../types.ts';

const ORIGIN = 'https://www.hackerrank.com';
const PROCESSED = 3;

const EXTENSIONS: Record<string, string> = {
  ada: 'adb', bash: 'sh', c: 'c', clojure: 'clj', coffeescript: 'coffee', cpp: 'cpp', cpp14: 'cpp', cpp20: 'cpp', csharp: 'cs',
  d: 'd', dart: 'dart', db2: 'sql', elixir: 'ex', erlang: 'erl', fortran: 'f90', fsharp: 'fs', go: 'go', groovy: 'groovy',
  haskell: 'hs', java: 'java', java8: 'java', java15: 'java', javascript: 'js', julia: 'jl', kotlin: 'kt', lua: 'lua',
  mysql: 'sql', objectivec: 'm', ocaml: 'ml', octave: 'm', oracle: 'sql', pascal: 'pas', perl: 'pl', php: 'php', pypy: 'py',
  pypy3: 'py', python: 'py', python3: 'py', r: 'r', racket: 'rkt', ruby: 'rb', rust: 'rs', sbcl: 'lisp', scala: 'scala',
  smalltalk: 'st', swift: 'swift', tcl: 'tcl', text: 'txt', tsql: 'sql', typescript: 'ts', visualbasic: 'vb',
};

interface Result { status?: string; score_processed?: number; testcase_status?: number[]; code?: string; language?: string }
export interface Challenge {
  slug: string; name: string; difficulty_name?: string; languages?: string[];
  track?: { name: string; track_name: string } | null;
}

const sleep = (ms: number) => new Promise(resolve => setTimeout(resolve, ms));

export function hackerrank(): Detector {
  // Opening an old submission calls the same address as a new verdict, so only follow one that comes after a submit.
  const waiting = new Set<string>();
  const known = new Set<string>();
  return {
    id: 'hackerrank',

    match(request) {
      // "master" is the practice area. Anything else is a contest, whose answers must not be published.
      const [, slug, id] = request.origin === ORIGIN
        ? /^\/rest\/contests\/master\/challenges\/([^/]+)\/submissions(?:\/(\d+))?$/.exec(request.pathname) ?? [] : [];
      if (!slug) return null;
      if (!id) waiting.add(slug);
      else if (known.has(id) || waiting.delete(slug)) {
        known.add(id);
        return id;
      }
      return null;
    },

    async resolve(id, request) {
      const result = await waitForResult(request);
      if (!isAccepted(result)) return null;
      const challenge = await get<Challenge>(request.pathname.replace(/\/submissions\/\d+$/, ''));
      return toSubmission(id, result, challenge);
    },
  };
}

async function get<T>(path: string): Promise<T> {
  for (let attempt = 0; attempt < 5; attempt++) {
    if (attempt) await sleep(2000);
    const response = await fetch(ORIGIN + path, { credentials: 'include', headers: { accept: 'application/json' } });
    if (response.status === 429 || response.status >= 500) continue;
    if (!response.ok) throw new Error(`HackerRank returned ${response.status}`);
    return ((await response.json()) as { model: T }).model;
  }
  throw new Error('HackerRank is not answering');
}

/** Polls at the pace of HackerRank's own page, which also waits for `score_processed` to reach 3. */
async function waitForResult(request: URL): Promise<Result> {
  for (let attempt = 0; attempt < 40; attempt++) {
    if (attempt) await sleep(3000);
    const result = await get<Result>(request.pathname);
    if (result.score_processed === PROCESSED) return result;
  }
  throw new Error('HackerRank took too long to give a verdict');
}

/** The status can carry extra words after "Accepted", so a failed test also rules it out. */
export const isAccepted = ({ status, testcase_status }: Result) =>
  !!status?.startsWith('Accepted') && !testcase_status?.includes(0);

export function toSubmission(id: string, { code, language = '' }: Result, challenge: Challenge): Submission {
  const extension = EXTENSIONS[language];
  if (!extension) throw new Error(`Unknown HackerRank language: ${language}`);
  if (!code) throw new Error('HackerRank did not return the accepted code');
  return {
    platform: 'hackerrank',
    id,
    number: null,
    slug: challenge.slug,
    title: challenge.name,
    url: `${ORIGIN}/challenges/${challenge.slug}/problem`,
    difficulty: challenge.difficulty_name ?? '',
    topics: [],
    category: category(challenge),
    extension,
    code,
  };
}

function category({ slug, track, languages }: Challenge): [string, string] {
  if (track) return [track.track_name, track.name];
  // HackerRank gives its shell and interview problems no track.
  if (languages?.length === 1 && languages[0] === 'bash') {
    return ['Linux Shell', slug.startsWith('text-processing') ? 'Text Processing' : 'Bash'];
  }
  return ['Other', 'General'];
}
