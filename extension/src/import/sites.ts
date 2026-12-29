import { read, type Details as ChefDetails, type Get } from '../platforms/codechef.ts';
import { codeOf, isPractice, isPublic, read as readForces, signedInAs, statusUrl, type Entry, type Status } from '../platforms/codeforces.ts';
import { isAccepted as isAcceptedGfg, toSubmission as fromGfg, type Detail, type Listed, type Problem } from '../platforms/gfg.ts';
import { read as readEarth, rowsOf, type Row } from '../platforms/hackerearth.ts';
import { isAccepted, toSubmission as fromHackerRank, type Challenge, type Result } from '../platforms/hackerrank.ts';
import { ACCEPTED, QUERY, toSubmission as fromLeetCode, type Details } from '../platforms/leetcode.ts';
import { load, save } from '../storage.ts';
import type { PlatformId, Submission } from '../types.ts';
import { Halt, signIn, type Site } from './tab.ts';

/** A problem the user has solved, before its code is read. */
export interface Past {
  /** The problem, as the site's list names it. */
  problem: string;
  /** The newest accepted submission, on sites whose list has it. */
  id?: string;
  /** What else the list says about it, for the site's own `read`. */
  entry?: unknown;
}
export interface Found { submission: Submission; at: number }

export interface Importer {
  /** How many times longer to wait between requests, for sites that allow fewer. */
  slower?: number;
  /** Whose account the site is signed in to, or nothing if it doesn't say. */
  account(site: Site): Promise<string | null | undefined>;
  /** Every solved problem, newest first where the site allows it. `limit` is how many extra requests a daily run may make for names. */
  list(site: Site, limit?: number): Promise<Past[]>;
  /** The newest accepted solution. Null if there is none to save, such as one that may belong to a running contest. */
  read(site: Site, past: Past): Promise<Found | null>;
  /** The name `list` uses for a problem that is already saved. */
  problem(submission: Submission): string;
}

const HOUR = 3_600_000;

async function graphql<T>(site: Site, query: string, variables: object): Promise<T | undefined> {
  return (await site.json<{ data?: T }>('https://leetcode.com/graphql/', { query, variables }))?.data;
}

const leetcode: Importer = {
  problem: s => s.slug,

  account: async site => (await site.maybe<{ data?: { userStatus?: { username?: string } } }>('https://leetcode.com/graphql/', { query: 'query studyOpsUser { userStatus { username } }' }))?.data?.userStatus?.username,

  async list(site) {
    const found = new Set<string>();
    for (let skip = 0; ; skip += 50) {
      const list = (await graphql<{ userProgressQuestionList: { totalNum: number; questions: { titleSlug: string }[] } | null }>(site,
        'query studyOpsSolved($filters: UserProgressQuestionListInput) { userProgressQuestionList(filters: $filters) { totalNum questions { titleSlug } } }',
        { filters: { skip, limit: 50, questionStatus: 'SOLVED' } }))?.userProgressQuestionList;
      if (!list) throw signIn('LeetCode');
      for (const q of list.questions) found.add(q.titleSlug);
      if (!list.questions.length || skip + 50 >= list.totalNum) return [...found].map(problem => ({ problem }));
    }
  },

  async read(site, { problem }) {
    const list = (await graphql<{ questionSubmissionList: { submissions: { id: string; timestamp: string }[] | null } | null }>(site,
      `query studyOpsAccepted($slug: String!) { questionSubmissionList(questionSlug: $slug, offset: 0, limit: 1, status: ${ACCEPTED}) { submissions { id timestamp } } }`,
      { slug: problem }))?.questionSubmissionList;
    const newest = list?.submissions?.[0];
    if (!newest) throw new Error('LeetCode did not list the submission');
    const at = Number(newest.timestamp) * 1000;
    // LeetCode's contests last an hour and a half, and the list doesn't say which submissions were made in one.
    if (Date.now() - at < 2 * HOUR) return null;
    const details = (await graphql<{ submissionDetails: Details | null }>(site, QUERY, { id: newest.id }))?.submissionDetails;
    if (details?.statusCode !== ACCEPTED) throw new Error('LeetCode did not return the accepted code');
    return { submission: fromLeetCode(newest.id, details), at };
  },
};

const RANK = 'https://www.hackerrank.com/rest/contests/master';
interface RankRow { id: number; status?: string; challenge?: { slug?: string } }

const hackerrank: Importer = {
  problem: s => s.slug,

  account: async site => (await site.maybe<{ model?: { username?: string } | null }>(`${RANK}/hackers/me`))?.model?.username,

  // "master" is the practice area, so contest answers never show up here.
  async list(site) {
    const newest = new Map<string, number>();
    let seen = 0;
    for (;;) {
      const page = await site.json<{ models: RankRow[]; total: number }>(`${RANK}/submissions/?offset=${seen}&limit=100`);
      if (!page?.models.length) break;
      seen += page.models.length;
      for (const { id, status, challenge } of page.models) {
        if (challenge?.slug && status?.startsWith('Accepted')) newest.set(challenge.slug, Math.max(id, newest.get(challenge.slug) ?? 0));
      }
      if (seen >= page.total) break;
    }
    // HackerRank gives signed-out visitors an empty list instead of an error.
    if (!seen) throw new Halt('Nothing found. If you have solved problems on HackerRank, sign in there, then refresh.');
    return [...newest].sort((a, b) => b[1] - a[1]).map(([problem, id]) => ({ problem, id: String(id) }));
  },

  async read(site, { problem, id }) {
    const base = `${RANK}/challenges/${encodeURIComponent(problem)}`;
    const result = (await site.json<{ model: Result & { created_at?: number } }>(`${base}/submissions/${id}`))?.model;
    if (!result || !isAccepted(result)) return null;
    const challenge = await site.json<{ model: Challenge }>(base);
    if (!challenge) throw new Error('HackerRank did not return the problem');
    return { submission: fromHackerRank(id!, result, challenge.model), at: (Number(result.created_at) || 0) * 1000 };
  },
};

const GFG = 'https://practiceapi.geeksforgeeks.org/api/latest/problems';

const gfg: Importer = {
  problem: s => s.slug,

  // The address its own pages ask for the name in the corner.
  account: async site => (await site.maybe<{ payload?: { handle?: string } }>('https://utilapi.geeksforgeeks.org/api/user/profile/', { domain: 'practice' }))?.payload?.handle,

  // GeeksforGeeks' delivery network repeats its last answer to these for up to a day, even a signed-out one after signing in.
  // Something new at the end of the address gets a current answer.
  async list(site, limit = Infinity) {
    const now = `&_=${Date.now()}`;
    const slugs = new Map<number, string>();
    for (let page: number | null = 1; page; ) {
      const list: { next: number | null; is_logged_in?: boolean; results: { id: number; slug: string; solved_status?: number }[] } | null =
        await site.json(`${GFG}/?pageMode=explore&status=solved&page=${page}${now}`);
      if (!list?.is_logged_in) throw signIn('GeeksforGeeks');
      for (const p of list.results) if (Number(p.solved_status) === 1) slugs.set(p.id, p.slug);
      page = list.next;
    }
    // That list leaves out some older problems. This one has every ID, but no names.
    const all = (await site.json<{ solved_problem_ids?: (number | string)[] | null }>(`${GFG}/user/solved/?pageMode=explore${now}`))?.solved_problem_ids ?? [];
    const names = await load('gfgNames');
    try {
      for (const id of all.map(Number)) {
        if (slugs.has(id)) continue;
        if (!names[id] && limit-- > 0) {
          const slug = (await site.json<{ results?: Problem }>(`${GFG}/${id}/`))?.results?.slug;
          if (slug) names[id] = slug;
        }
        if (names[id]) slugs.set(id, names[id]);
      }
    } finally {
      await save('gfgNames', names);
    }
    return [...new Set(slugs.values())].map(problem => ({ problem }));
  },

  async read(site, { problem }) {
    const list = (await site.json<{ results?: { submissions?: Listed[] } }>(`${GFG}/${problem}/submissions/user/`))?.results?.submissions;
    const accepted = list?.find(isAcceptedGfg);
    if (!accepted) throw new Error('GeeksforGeeks no longer lists the submission');
    const detail = await site.json<Detail & { results?: Detail }>(`${GFG}/submissions/${encodeURIComponent(accepted.submission_id)}/`);
    const about = await site.json<{ results: Problem }>(`${GFG}/${problem}/`);
    if (!detail || !about) throw new Error('GeeksforGeeks did not return the accepted code');
    return { submission: fromGfg(accepted, detail.results ?? detail, about.results), at: 0 };
  },
};

const CHEF = 'https://www.codechef.com';

/** Reads the rows of CodeChef's "Recent Activity" table, which only comes as HTML. */
export function chefRows(html: string): { problem: string; id?: string; accepted: boolean }[] {
  return html.split(/<tr\b/).flatMap(row => {
    const problem = /href='[^']*\/problems\/([A-Z0-9_]+)'/.exec(row)?.[1];
    return problem ? [{ problem, id: /\/viewsolution\/(\d+)/.exec(row)?.[1], accepted: /title='accepted'/.test(row) }] : [];
  });
}

/** The page about a problem anyone can open also says who is asking. */
const CHEF_USER = `${CHEF}/api/contests/PRACTICE/problems/TEST`;
type ChefUser = { user?: { username?: string | null } };

const codechef: Importer = {
  problem: s => s.slug.split('-')[0]!,

  account: async site => (await site.maybe<ChefUser>(CHEF_USER))?.user?.username,

  async list(site) {
    const user = (await site.json<ChefUser>(CHEF_USER))?.user?.username;
    if (!user) throw signIn('CodeChef');
    const newest = new Map<string, string>();
    for (let page = 0, pages = 1; page < pages; page++) {
      const table = await site.json<{ max_page: number; content: string }>(`${CHEF}/recent/user?page=${page}&user_handle=${encodeURIComponent(user)}`);
      if (!table) break;
      pages = Number(table.max_page) || 0;
      for (const { problem, id, accepted } of chefRows(table.content)) {
        if (accepted && id && Number(id) > Number(newest.get(problem) ?? 0)) newest.set(problem, id);
      }
    }
    return [...newest].sort((a, b) => Number(b[1]) - Number(a[1])).map(([problem, id]) => ({ problem, id }));
  },

  async read(site, { id }) {
    const get: Get = async (path, missingOk) => {
      const reply = await site.json<any>(`${CHEF}/api/${path}`);
      if (!reply && !missingOk) throw new Error('CodeChef did not return the accepted code');
      return reply;
    };
    const details = (await get<{ data?: ChefDetails }>(`submission-details/${id}`))?.data;
    if (details?.submitResult?.result_code !== 'accepted') return null;
    const { isPracticeContest, submissionDate = 0 } = details.other_details ?? {};
    // CodeChef's longest contests ran for ten days.
    if (Number(isPracticeContest) !== 1 && Date.now() - submissionDate < 14 * 24 * HOUR) return null;
    return { submission: await read(get, id!, details), at: submissionDate };
  },
};

/** A light page. Every page shows who is signed in, and the API can't tell. */
const forcesUser = async (site: Site) => signedInAs(await site.text('https://codeforces.com/help', page => page.includes('/logout"') || page.includes('/enter')));

const codeforces: Importer = {
  slower: 4, // Its API allows one request every two seconds.
  problem: s => s.slug.split('-')[0]!,

  account: forcesUser,

  async list(site) {
    const user = await forcesUser(site);
    const reply = user && await site.json<Status>(statusUrl(decodeURIComponent(user)));
    if (!reply) throw signIn('Codeforces');
    if (!reply.result) throw new Error(`Codeforces said: ${reply.comment}`);
    const newest = new Map<string, Entry>();
    // Newest first, so the first one of each problem stays.
    for (const entry of reply.result) if (entry.verdict === 'OK' && isPublic(entry) && !newest.has(codeOf(entry))) newest.set(codeOf(entry), entry);
    return [...newest].map(([problem, entry]) => ({ problem, id: String(entry.id), entry }));
  },

  async read(site, past) {
    const entry = past.entry as Entry;
    const at = entry.creationTimeSeconds * 1000;
    // The longest contests here run for about two weeks.
    if (!isPractice(entry) && Date.now() - at < 14 * 24 * HOUR) return null;
    return { submission: await readForces(site, entry), at };
  },
};

const EARTH = 'https://www.hackerearth.com';

/** The site's own header asks for this. It links to the user's profile, such as /@octo. */
async function earthUser(site: Site): Promise<string | null> {
  const header = await site.json<{ is_logged_in?: boolean }>(`${EARTH}/community-header/api/header/`);
  if (!header?.is_logged_in) return null;
  const name = /"(?:https:\/\/www\.hackerearth\.com)?\/@([\w.-]+)\/?"/.exec(JSON.stringify(header))?.[1];
  if (!name) throw new Halt('HackerEarth did not say which account is signed in.');
  return name;
}

const hackerearth: Importer = {
  slower: 2,
  problem: s => s.slug,

  account: earthUser,

  async list(site) {
    const user = await earthUser(site);
    if (!user) throw signIn('HackerEarth');
    const newest = new Map<string, Row>();
    for (let page = 1; ; page++) {
      const { data = '' } = (await site.json<{ data?: string }>(`${EARTH}/AJAX/feed/newsfeed/submission/user/${encodeURIComponent(user)}/?result=AC&page=${page}`)) ?? {};
      for (const row of rowsOf(data)) if (row.accepted && !newest.has(row.slug.toLowerCase())) newest.set(row.slug.toLowerCase(), row);
      if (!data.includes(`data-gotopage="${page + 1}"`)) break;
    }
    return [...newest].map(([problem, entry]) => ({ problem, id: entry.id, entry }));
  },

  async read(site, past) {
    const row = past.entry as Row;
    return { submission: await readEarth(site, row.id, row, row.language), at: row.at };
  },
};

export const IMPORTERS: Partial<Record<PlatformId, Importer>> = { leetcode, hackerrank, gfg, codechef, codeforces, hackerearth };
