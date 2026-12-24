import type { Detector, Submission } from '../types.ts';

const ORIGIN = 'https://leetcode.com';
const ACCEPTED = 10;

/** LeetCode's language names, from its `languageList` query. */
const EXTENSIONS: Record<string, string> = {
  bash: 'sh', c: 'c', cpp: 'cpp', csharp: 'cs', dart: 'dart', elixir: 'ex', erlang: 'erl', golang: 'go', java: 'java',
  javascript: 'js', kotlin: 'kt', mssql: 'sql', mysql: 'sql', oraclesql: 'sql', php: 'php', postgresql: 'sql',
  python: 'py', python3: 'py', pythondata: 'py', racket: 'rkt', ruby: 'rb', rust: 'rs', scala: 'scala', swift: 'swift',
  typescript: 'ts',
};

const QUERY = `query studyOpsSubmission($id: ID!) {
  submissionDetails(submissionIdV2: $id) {
    code
    statusCode
    lang { name }
    question { questionFrontendId title titleSlug difficulty topicTags { name } }
  }
}`;

interface Details {
  code: string;
  statusCode: number;
  lang: { name: string };
  question: { questionFrontendId: string; title: string; titleSlug: string; difficulty: string; topicTags: { name: string }[] };
}

const sleep = (ms: number) => new Promise(resolve => setTimeout(resolve, ms));

export const leetcode: Detector = {
  id: 'leetcode',

  match(request, page) {
    // Contest answers must not reach a public repository while the contest is running.
    if (request.origin !== ORIGIN || page.pathname.startsWith('/contest/')) return null;
    // LeetCode's page has two verdict addresses. "Run" shares the first, with an ID like runcode_123, which this leaves out.
    return /^\/submissions\/detail\/(?:(\d+)|([\w-]+)\/v2)\/check\/?$/.exec(request.pathname)?.slice(1).find(Boolean) ?? null;
  },

  async resolve(id, request) {
    if (!(await waitForVerdict(request))) return null;
    return toSubmission(id, await details(id));
  },
};

interface Verdict { state?: string; status_code?: number; compare_result?: string; ai_state?: string }

/** True if accepted, false for any other verdict, null while judging. Follows the rules in LeetCode's own page. */
export function isAccepted({ state, status_code, compare_result, ai_state }: Verdict): boolean | null {
  if (!state || state === 'FAILURE' || state === 'REVOKED' || ai_state === 'FAILURE') return false;
  // Some problems get a second, AI judgement after the tests pass.
  if (state !== 'SUCCESS' || ai_state === 'PENDING' || ai_state === 'STARTED') return null;
  return status_code === ACCEPTED && !compare_result?.includes('0');
}

async function waitForVerdict(request: URL): Promise<boolean> {
  for (let attempt = 0; attempt < 60; attempt++) {
    if (attempt) await sleep(1000);
    const response = await fetch(request, { credentials: 'include' });
    if (response.status === 429 || response.status >= 500) continue;
    if (!response.ok) throw new Error(`LeetCode returned ${response.status} for the verdict`);
    const accepted = isAccepted((await response.json()) as Verdict);
    if (accepted !== null) return accepted;
  }
  throw new Error('LeetCode took too long to give a verdict');
}

async function details(id: string): Promise<Details> {
  const csrf = /(?:^|;\s*)csrftoken=([^;]+)/.exec(document.cookie)?.[1] ?? '';
  // The details can lag a moment behind the verdict.
  for (let attempt = 0; attempt < 5; attempt++) {
    if (attempt) await sleep(1000);
    const response = await fetch(`${ORIGIN}/graphql/`, {
      method: 'POST',
      credentials: 'include',
      headers: { 'content-type': 'application/json', 'x-csrftoken': csrf },
      body: JSON.stringify({ operationName: 'studyOpsSubmission', query: QUERY, variables: { id } }),
    });
    if (response.status === 429 || response.status >= 500) continue;
    if (!response.ok) throw new Error(`LeetCode returned ${response.status} for the submission`);
    const found = ((await response.json()) as { data?: { submissionDetails?: Details | null } }).data?.submissionDetails;
    if (found?.statusCode === ACCEPTED) return found;
  }
  throw new Error('LeetCode did not return the accepted code');
}

export function toSubmission(id: string, { code, lang, question }: Details): Submission {
  const extension = EXTENSIONS[lang.name];
  if (!extension) throw new Error(`Unknown LeetCode language: ${lang.name}`);
  return {
    platform: 'leetcode',
    id,
    number: Number(question.questionFrontendId),
    slug: question.titleSlug,
    title: question.title,
    url: `${ORIGIN}/problems/${question.titleSlug}/`,
    difficulty: question.difficulty,
    topics: question.topicTags.map(t => t.name),
    extension,
    code,
  };
}
