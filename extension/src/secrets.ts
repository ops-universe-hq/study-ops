/** Thrown instead of committing a solution that seems to contain something private. */
export class Held extends Error {}

// Keys and tokens whose own shape gives them away.
const KNOWN: [kind: string, shape: RegExp][] = [
  ['a private key', /-----BEGIN (?:[A-Z0-9]+ )*PRIVATE KEY(?: BLOCK)?-----/],
  ['a GitHub token', /\b(?:gh[pousr]_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,})/],
  ['a GitLab token', /\bglpat-[\w-]{20,}/],
  ['an AWS access key', /\b(?:AKIA|ASIA)[A-Z0-9]{16}\b/],
  ['a Google key', /\b(?:AIza[\w-]{35}|GOCSPX-[\w-]{20,}|ya29\.[\w-]{20,})/],
  ['a Slack token', /\bxox[a-z]-[\w-]{10,}|hooks\.slack\.com\/services\/\w+/],
  ['a Stripe key', /\b[rs]k_(?:live|test)_[A-Za-z0-9]{16,}/],
  ['an API key', /\b(?:sk-[\w-]{20,}|xai-\w{20,}|gsk_\w{20,}|hf_[A-Za-z0-9]{30,}|npm_[A-Za-z0-9]{36}|pypi-[\w-]{30,}|SG\.[\w-]{16,}\.[\w-]{16,})/],
  ['a bot token', /\b\d{8,10}:AA[\w-]{33}|discord(?:app)?\.com\/api\/webhooks\/\d+/],
  ['a sign-in token', /\beyJ[\w-]{10,}\.eyJ[\w-]{10,}\.[\w-]{10,}|\bBearer [\w.~+/-]{20,}/],
  ['an address with a password in it', /\b[a-z][a-z0-9+.-]*:\/\/[^\s/:@'"`]*:[^\s/@'"`]{3,}@[\w[]/i],
];

/** A value given to something with a name such as password or API_KEY, in quotes or not. */
const NAMED = /(?:passw(?:or)?d|passphrase|pwd|secret|token|credentials?|(?:api|access|private|secret|auth|client|encryption|signing)[_-]?key)\w*["'`]?\]?\s*(?::\s*\w+\s*)?(?::=|=>|[:=])\s*(?:(["'`])(.{8,}?)\1|([\w+/=.@!#$%^&*-]{8,})(?=\s|[;,]|$))/gi;
const QUOTED = /(["'`])([A-Za-z0-9+/_=-]{32,})\1/g;
/** Alphabets, as in a base-62 encoder, and values that only stand in for a real one. */
const HARMLESS = /abcdef|qwerty|012345|123456|your|example|placeholder|changeme|xxxx|\*\*\*\*|\.\.\./i;

/** Bits per character. Words stay under about 3.5, and random keys come out higher. */
function randomness(text: string): number {
  const counts = new Map<string, number>();
  for (const c of text) counts.set(c, (counts.get(c) ?? 0) + 1);
  return [...counts.values()].reduce((sum, n) => sum - n / text.length * Math.log2(n / text.length), 0);
}
const kinds = (text: string) => [/[a-z]/, /[A-Z]/, /\d/, /[^A-Za-z0-9]/].filter(k => k.test(text)).length;

function inLine(line: string): string | undefined {
  const known = KNOWN.find(([, shape]) => shape.test(line));
  if (known) return known[0];
  for (const [, , quoted, bare] of line.matchAll(NAMED)) {
    const value = quoted ?? bare!;
    if (/\s/.test(value) || HARMLESS.test(value)) continue;
    // Without quotes it is usually a variable or a call, so it has to look more like a password.
    if (quoted ? kinds(value) > 1 && /[^A-Za-z_]/.test(value) : /\d/.test(value) && (kinds(value) > 2 || randomness(value) > 3.6)) return 'a password or key';
  }
  for (const [, , value] of line.matchAll(QUOTED)) {
    if (!HARMLESS.test(value!) && /[a-z]/.test(value!) && /[A-Z]/.test(value!) && /\d/.test(value!) && randomness(value!) > 4.2) return 'a long random key';
  }
}

/** Says what in this text looks private and where, such as "a GitHub token on line 3". It never repeats the value. */
export function findSecret(text: string): string | null {
  const lines = text.split(/\r?\n/);
  for (const [i, line] of lines.entries()) {
    const kind = inLine(line);
    if (kind) return `${kind} on line ${i + 1}`;
  }
  return null;
}
