import { PLATFORMS } from './platforms/index.ts';
import { LOGOS } from './platforms/logos.ts';
import type { Submission } from './types.ts';
import { DOWNLOADS } from './update.ts';

const CSS = `
  :host { color-scheme: light dark; --ink: light-dark(#151833, #e9eaf6); --mute: light-dark(#5a6080, #9aa1bf); --line: light-dark(#dcdff0, #343c5e);
    --soft: light-dark(#f3f3fb, #20263f); --link: light-dark(#5b4be0, #a99dff); --state: light-dark(#047857, #34d399); --brand: var(--mute); }
  * { box-sizing: border-box; }
  .card { position: fixed; right: 20px; bottom: 20px; z-index: 2147483647; width: 360px; max-width: calc(100vw - 40px); overflow: hidden; text-align: left;
    border: 1px solid var(--line); border-radius: 14px; background: light-dark(#fff, #151a2e); color: var(--ink);
    font: 14px/1.45 system-ui, sans-serif; letter-spacing: normal; box-shadow: 0 16px 40px rgba(13, 16, 32, .28); }
  .card.new { animation: enter .25s ease-out; }
  .card::before { content: ''; display: block; height: 4px; background: linear-gradient(90deg, #7a68ff, #5558ea 60%, #22b4cd); }
  .warn { --state: light-dark(#a35400, #fbbf24); }
  .saving { --state: var(--link); }
  .leetcode { --brand: light-dark(#c77400, #ffa116); } .hackerrank { --brand: light-dark(#00994a, #00ea64); }
  .gfg { --brand: light-dark(#2f8d46, #45b862); } .codechef { --brand: light-dark(#5b4638, #b99378); }
  .codeforces { --brand: light-dark(#1f8acb, #3aa5e6); } .hackerearth { --brand: light-dark(#323754, #8b93f8); }
  header { display: flex; align-items: center; gap: 8px; padding: 12px 10px 0 16px; font-weight: 600; color: var(--state); }
  header svg { flex: none; width: 20px; height: 20px; }
  .spin { transform-origin: center; animation: spin .9s linear infinite; }
  button { margin-left: auto; width: 28px; height: 28px; padding: 6px; border: 0; border-radius: 7px; background: none; color: var(--mute); cursor: pointer; }
  button:hover { background: var(--soft); color: var(--ink); }
  button svg { display: block; width: 16px; height: 16px; }
  .body { padding: 8px 16px 14px; }
  .title { font-size: 16px; font-weight: 650; line-height: 1.35; overflow-wrap: anywhere; }
  .facts { display: flex; flex-wrap: wrap; align-items: center; gap: 6px; margin-top: 8px; font-size: 12px; }
  .site { display: inline-flex; align-items: center; gap: 6px; margin-right: 2px; font-size: 13px; font-weight: 600; }
  .site svg { width: 16px; height: 16px; fill: var(--brand); }
  .chip { padding: 2px 8px; border-radius: 99px; background: var(--soft); }
  .easy { color: light-dark(#047857, #34d399); } .medium { color: light-dark(#a35400, #fbbf24); } .hard { color: light-dark(#c02648, #ff8198); }
  .topics { margin-top: 8px; font-size: 13px; color: var(--mute); }
  header + footer { margin-top: 8px; }
  footer { display: flex; align-items: center; gap: 12px; padding: 10px 16px; border-top: 1px solid var(--line); background: light-dark(#fafaff, #11162a); font-size: 13px; }
  .update { background: var(--soft); }
  .where { flex: 1; min-width: 0; overflow-wrap: anywhere; }
  .where small { display: block; font-size: 12px; color: var(--mute); }
  a { flex: none; color: var(--link); font-weight: 600; text-decoration: none; }
  a:hover { text-decoration: underline; }
  :focus-visible { outline: 2px solid var(--link); outline-offset: 2px; }
  @keyframes enter { from { opacity: 0; transform: translateY(12px); } }
  @keyframes spin { to { transform: rotate(360deg); } }
  @media (prefers-reduced-motion: reduce) { .card.new, .spin { animation: none; } }`;

const TICK = 'M9 16.2 4.8 12l-1.4 1.4L9 19 21 7l-1.4-1.4z';
const ALERT = 'M12 2 1 21h22zm1 16h-2v-2h2zm0-4h-2V9h2z';
const RING = 'M12 3a9 9 0 1 0 9 9h-2.5A6.5 6.5 0 1 1 12 5.5z';
const CROSS = 'M18.3 7.1 13.4 12l4.9 4.9-1.4 1.4L12 13.4l-4.9 4.9-1.4-1.4L10.6 12 5.7 7.1l1.4-1.4L12 10.6l4.9-4.9z';

// Several languages can share an extension. Those are left out where the extension alone would be a guess.
const LANGUAGES: Record<string, string> = {
  c: 'C', clj: 'Clojure', cpp: 'C++', cs: 'C#', css: 'CSS', d: 'D', dart: 'Dart', erl: 'Erlang', ex: 'Elixir', fs: 'F#', go: 'Go', hs: 'Haskell', html: 'HTML', java: 'Java',
  jl: 'Julia', js: 'JavaScript', kt: 'Kotlin', lua: 'Lua', ml: 'OCaml', pas: 'Pascal', php: 'PHP', pl: 'Perl', py: 'Python', r: 'R', rb: 'Ruby', rkt: 'Racket', rs: 'Rust',
  scala: 'Scala', sh: 'Bash', sql: 'SQL', swift: 'Swift', ts: 'TypeScript',
};

export interface Notice {
  kind: 'saving' | 'ok' | 'warn';
  /** What happened, in a few words. */
  heading: string;
  /** The problem it is about, if that is known. */
  submission?: Submission | undefined;
  /** Where it was saved, or what to do next. */
  text?: string | undefined;
  detail?: string | undefined;
  link?: string | undefined;
  /** A newer version of the extension, if there is one. */
  update?: string | undefined;
}

function make<K extends keyof HTMLElementTagNameMap>(tag: K, className = '', ...children: (Node | string)[]): HTMLElementTagNameMap[K] {
  const element = Object.assign(document.createElement(tag), { className });
  element.append(...children);
  return element;
}

function icon(d: string, className = '') {
  const svg = document.createElementNS('http://www.w3.org/2000/svg', 'svg');
  const path = document.createElementNS('http://www.w3.org/2000/svg', 'path');
  svg.setAttribute('viewBox', '0 0 24 24');
  svg.setAttribute('aria-hidden', 'true');
  svg.setAttribute('fill', 'currentColor');
  if (className) svg.setAttribute('class', className);
  path.setAttribute('d', d);
  svg.append(path);
  return svg;
}

function facts({ platform, title, number, difficulty, extension, topics }: Submission): HTMLElement[] {
  const site = make('span', 'site', PLATFORMS.find(p => p.id === platform)?.name ?? platform);
  const logo = icon(LOGOS[platform] ?? '');
  logo.removeAttribute('fill');
  site.prepend(logo);
  const row = make('div', 'facts', site);
  // CodeChef rates problems with a number instead of a word.
  const level = /^\d+$/.test(difficulty) ? `Rated ${difficulty}` : difficulty && difficulty[0]!.toUpperCase() + difficulty.slice(1);
  if (level) row.append(make('span', `chip ${/^(easy|medium|hard)$/i.exec(level)?.[0].toLowerCase() ?? ''}`, level));
  if (LANGUAGES[extension]) row.append(make('span', 'chip', LANGUAGES[extension]));
  const list = [make('div', 'title', number ? `${number}. ${title}` : title), row];
  if (topics.length) list.push(make('div', 'topics', topics.slice(0, 3).join(', ') + (topics.length > 3 ? ` and ${topics.length - 3} more` : '')));
  return list;
}

let host: HTMLElement | undefined;
let timer: ReturnType<typeof setTimeout>;

/** Shows a card in the corner of the page, isolated from the page's own styles. A new one takes the place of the last. */
export function toast({ kind, heading, submission, text, detail, link, update }: Notice) {
  const replaces = host?.isConnected;
  if (!replaces) {
    host = document.createElement('study-ops-toast');
    host.attachShadow({ mode: 'open' });
    document.documentElement.append(host);
  }
  const shown = host!;
  const close = make('button', '', icon(CROSS));
  close.type = 'button';
  close.setAttribute('aria-label', 'Close');
  close.addEventListener('click', () => shown.remove());

  const card = make('div', `card ${kind} ${submission?.platform ?? ''} ${replaces ? '' : 'new'}`,
    make('header', '', icon({ saving: RING, ok: TICK, warn: ALERT }[kind], kind === 'saving' ? 'spin' : ''), make('span', '', heading), close));
  card.setAttribute('role', 'status');
  if (submission) card.append(make('div', 'body', ...facts(submission)));
  if (text) {
    const where = make('div', 'where', text);
    if (detail) where.append(make('small', '', detail));
    const footer = make('footer', '', where);
    if (link) footer.append(Object.assign(make('a', '', 'View'), { href: link, target: '_blank', rel: 'noopener' }));
    card.append(footer);
  }
  if (update) {
    const get = Object.assign(make('a', '', 'Update'), { href: DOWNLOADS, target: '_blank', rel: 'noopener' });
    card.append(make('footer', 'update', make('div', 'where', `study-ops ${update} is out`), get));
  }
  const style = make('style');
  style.textContent = CSS;
  shown.shadowRoot!.replaceChildren(style, card);

  // It stays while the pointer or keyboard is on it, and while saving, which GitHub can take a while over.
  const leave = () => {
    clearTimeout(timer);
    timer = setTimeout(() => shown.remove(), { saving: 120_000, ok: 10_000, warn: 20_000 }[kind]);
  };
  const stay = () => clearTimeout(timer);
  card.addEventListener('pointerenter', stay);
  card.addEventListener('pointerleave', leave);
  card.addEventListener('focusin', stay);
  card.addEventListener('focusout', leave);
  leave();
}
