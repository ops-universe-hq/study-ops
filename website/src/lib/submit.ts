import type { Lang, PlatformId } from '../data/types';

export interface Submission {
  title: string;
  platform: PlatformId;
  url: string;
  number?: string;
  difficulty?: 'Easy' | 'Medium' | 'Hard';
  summary: string;
  solution?: { lang: Lang; code: string };
  name?: string;
}

/**
 * Hook for the submission bot. NOT CONNECTED YET.
 *
 * Planned flow: POST the submission (plus the captcha token) to a small backend.
 * The backend runs a GitHub App ("bot") that opens a pull request in
 * ops-universe-hq/study-ops adding the problem folder:
 *   - README.md with the title, platform, link and the submitter's summary
 *   - the solution file, if one was given; without one the problem is listed as "Wanted"
 * The project owner reviews the PR; once merged, the problem shows on the site.
 *
 * Until that exists this resolves without sending anything, and the page says so.
 */
export async function submitProblem(_s: Submission, _captchaToken: string | null): Promise<{ sent: false }> {
  return { sent: false };
}

// Carries the visitor's search and platform from an empty result into the submit form.
let prefill: { title: string; platform: string } | null = null;
export const setPrefill = (p: { title: string; platform: string }) => { prefill = p; };
// Reading and clearing are separate because React may run a state initializer twice.
export const getPrefill = () => prefill;
export const clearPrefill = () => { prefill = null; };
