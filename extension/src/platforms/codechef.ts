import type { Detector, Submission } from '../types.ts';

const ORIGIN = 'https://www.codechef.com';

interface Details { submitResult?: { result_code?: string | null }; other_details?: { problemCode?: string } }
interface Code { code?: string; language?: { id: string | number } }
export interface Language { id: string | number; extension: string }
export interface Problem {
  problem_code: string; problem_name: string; difficulty_rating?: string | null;
  user_tags?: string[] | null; computed_tags?: string[] | null;
}

const sleep = (ms: number) => new Promise(resolve => setTimeout(resolve, ms));

/** `pollMs` is only changed by tests. */
export const codechef = (pollMs = 3000): Detector => ({
  id: 'codechef',

  match(request, page) {
    // Practice pages start with these. Contest pages start with the contest's code, and their answers must not be published.
    if (request.origin !== ORIGIN || !/^\/(problems|practice|submit)\//.test(page.pathname)) return null;
    if (request.pathname !== '/api/ide/submit') return null;
    return /^\d+$/.exec(request.searchParams.get('solution_id') ?? '')?.[0] ?? null;
  },

  async resolve(id) {
    const problemCode = await acceptedProblem(id, pollMs);
    if (!problemCode) return null;
    const path = encodeURIComponent(problemCode);
    const [code, problem, { languages }] = await Promise.all([
      get<{ data: Code }>(`submission-code/${id}`),
      get<Problem>(`contests/PRACTICE/problems/${path}`),
      get<{ languages: Language[] }>(`ide/PRACTICE/languages/${path}`),
    ]);
    return toSubmission(id, code.data, problem, languages);
  },
});

/** Waits for the verdict. Returns the problem's code if accepted, or null for anything else, including partial scores. */
async function acceptedProblem(id: string, pollMs: number): Promise<string | null> {
  for (let attempt = 0; attempt < 60; attempt++) {
    if (attempt) await sleep(pollMs);
    // A brand new submission may not be readable yet.
    const details = await get<{ data?: Details }>(`submission-details/${id}`, true);
    const verdict = details?.data?.submitResult?.result_code;
    if (!verdict || verdict === 'wait') continue;
    if (verdict !== 'accepted') return null;
    const problem = details.data?.other_details?.problemCode;
    if (!problem) throw new Error('CodeChef did not say which problem this was');
    return problem;
  }
  throw new Error('CodeChef took too long to give a verdict');
}

async function get<T>(path: string, missingOk: true): Promise<T | null>;
async function get<T>(path: string): Promise<T>;
async function get<T>(path: string, missingOk = false): Promise<T | null> {
  for (let attempt = 0; attempt < 5; attempt++) {
    if (attempt) await sleep(2000);
    const response = await fetch(`${ORIGIN}/api/${path}`, { credentials: 'include', cache: 'no-store' });
    if (response.status === 404 && missingOk) return null;
    if (response.status === 429 || response.status >= 500) continue;
    if (!response.ok) throw new Error(`CodeChef returned ${response.status}`);
    return (await response.json()) as T;
  }
  throw new Error('CodeChef is not answering');
}

export function toSubmission(id: string, { code, language }: Code, problem: Problem, languages: Language[]): Submission {
  const extension = languages.find(l => String(l.id) === String(language?.id))?.extension;
  if (!extension) throw new Error(`Unknown CodeChef language: ${language?.id}`);
  if (!code) throw new Error('CodeChef did not return the accepted code');
  const name = problem.problem_name.toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '');
  const topics = problem.user_tags?.length ? problem.user_tags : problem.computed_tags;
  return {
    platform: 'codechef',
    id,
    number: null,
    slug: name ? `${problem.problem_code}-${name}` : problem.problem_code,
    title: problem.problem_name,
    url: `${ORIGIN}/problems/${problem.problem_code}`,
    // CodeChef rates problems with a number. Unrated ones have none, or a negative one.
    difficulty: Number(problem.difficulty_rating) > 0 ? String(problem.difficulty_rating) : '',
    topics: topics ?? [],
    // CodeChef's own list says "ktl", which no editor recognises.
    extension: extension === 'ktl' ? 'kt' : extension,
    code,
  };
}
