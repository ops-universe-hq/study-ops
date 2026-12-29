import { PLATFORMS } from '../platforms/index.ts';
import { DAILY_LIMIT, heldBack, load, save, type Import } from '../storage.ts';
import type { Message, PlatformId } from '../types.ts';
import { logo } from './logo.ts';

const number = (n: number) => n.toLocaleString('en');
const percent = (have: number, total: number) => Math.floor(have / total * 100);

/** Roughly how long is left, once there is enough to go by. */
export function timeLeft({ total, have, from }: Import, now = Date.now()): string {
  if (total === undefined || !from || have - from.have < 5) return '';
  const minutes = (now - from.at) / (have - from.have) * (total - have) / 60_000;
  if (minutes < 1) return 'Less than a minute left';
  return minutes < 90 ? `About ${Math.round(minutes)} min left` : `About ${Math.round(minutes / 60)} hours left`;
}

/** The line under a site's bar. */
export function describe(one: Import | undefined): string {
  if (!one) return 'Not checked yet';
  const { state, total, have, note, there } = one;
  if (state === 'running') return total === undefined ? 'Counting what you solved…' : timeLeft(one) || 'Importing…';
  if (state === 'stopped') return 'Stopped. Refresh to carry on.';
  if (note) return note;
  return total === 0 ? 'No solved problems yet' : have === total ? there ? `All saved, ${number(there)} of them already on GitHub` : 'All saved' : `${number(total! - have)} not saved`;
}

const send = (message: Message) => chrome.runtime.sendMessage(message);

/** Starts bringing in past solutions, from one site or all. The background carries on after this page closes. */
export const startImport = (platform?: PlatformId) => send({ type: 'import', platform });

function setBar(bar: HTMLProgressElement, have: number, total: number | undefined, busy: boolean) {
  bar.max = total || 1;
  // Without a value, the bar moves by itself, which fits while the problems are still being counted.
  if (busy && total === undefined) bar.removeAttribute('value');
  else bar.value = total ? have : 0;
}

/** Fills `box` with a bar for each site and one for all of them, with buttons to start and stop. Returns the function that redraws it. */
export function pastSolutions(box: HTMLElement) {
  let imports: Partial<Record<PlatformId, Import>> = {};
  const isBusy = (id: PlatformId) => imports[id]?.state === 'running';
  const make = <K extends keyof HTMLElementTagNameMap>(tag: K, className = '') => Object.assign(document.createElement(tag), { className });

  // Built once and then only updated, so a button keeps its focus while the numbers change.
  function row(label: Node[], name: string, press: () => void) {
    const element = make('div', 'site');
    const title = make('b');
    title.append(...label);
    const amount = make('span', 'amount');
    const bar = make('progress');
    bar.setAttribute('aria-label', name);
    const note = make('small', 'mute');
    const button = make('button', 'quiet small');
    button.type = 'button';
    button.addEventListener('click', press);
    element.append(title, amount, button, bar, note);
    return { element, amount, bar, note, button };
  }

  const all = row(['All sites'].map(t => document.createTextNode(t)), 'All sites', () =>
    void (PLATFORMS.some(p => isBusy(p.id)) ? send({ type: 'stop' }) : startImport()));
  all.element.classList.add('all');
  all.button.className = 'small';
  const sites = PLATFORMS.map(p => {
    const one = row([logo(p.id), document.createTextNode(p.name)], p.name, () => void (isBusy(p.id) ? send({ type: 'stop', platform: p.id }) : startImport(p.id)));
    one.element.dataset.platform = p.id;
    return { id: p.id, name: p.name, ...one };
  });
  const daily = make('input');
  daily.type = 'checkbox';
  daily.addEventListener('change', () => void save('daily', { on: daily.checked, last: Date.now() }));
  const choice = make('label', 'daily');
  const about = make('small', 'mute');
  about.textContent = `Off unless you tick this. While your browser is open, it reads up to ${DAILY_LIMIT} problems from each site once a day, starting tomorrow.`;
  const words = make('span');
  words.append('Do this every day', about);
  choice.append(daily, words);

  const held = make('div', 'held');
  held.setAttribute('role', 'status');
  box.replaceChildren(held, all.element, ...sites.map(s => s.element), choice);

  async function showHeld() {
    const list = await heldBack();
    held.hidden = !list.length;
    if (!list.length) return held.replaceChildren();
    const title = make('b');
    title.textContent = `Kept off GitHub: ${number(list.length)}`;
    const why = make('p');
    why.textContent = 'These look like they contain something private, so they are saved only in this browser. To send one, remove that part and submit it again.';
    const items = make('ul');
    items.append(...list.map(({ submission: s, held }) => {
      const item = make('li');
      const link = Object.assign(make('a'), { href: s.url, target: '_blank', rel: 'noopener', textContent: s.title });
      item.append(link, ` (${PLATFORMS.find(p => p.id === s.platform)?.name}). ${held}`);
      return item;
    }));
    held.replaceChildren(title, why, items);
  }

  return async () => {
    imports = await load('imports');
    daily.checked = (await load('daily')).on;
    await showHeld();
    const amount = (have: number, total?: number) => total ? `${number(have)} of ${number(total)} (${percent(have, total)}%)` : '';
    for (const s of sites) {
      const one = imports[s.id];
      const busy = isBusy(s.id);
      s.amount.textContent = amount(one?.have ?? 0, one?.total);
      setBar(s.bar, one?.have ?? 0, one?.total, busy);
      s.note.textContent = (one?.account && one.state !== 'failed' ? `Account: ${one.account}. ` : '') + describe(one);
      s.button.textContent = busy ? 'Stop' : 'Refresh';
      s.button.setAttribute('aria-label', `${busy ? 'Stop' : 'Refresh'} ${s.name}`);
    }
    const known = Object.values(imports);
    const busy = known.filter(i => i.state === 'running').length;
    const have = known.reduce((n, i) => n + (i.total ? i.have : 0), 0);
    const total = known.reduce((n, i) => n + (i.total ?? 0), 0);
    all.amount.textContent = amount(have, total);
    setBar(all.bar, have, total || undefined, busy > 0);
    all.note.textContent = busy ? `${busy} ${busy === 1 ? 'site' : 'sites'} running` : !known.length ? 'Not checked yet' : have === total && total ? 'Everything is saved' : 'Not running';
    all.button.textContent = busy ? 'Stop all' : 'Refresh all';
  };
}
