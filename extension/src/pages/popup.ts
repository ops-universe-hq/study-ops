import { PLATFORMS, solvedSummary } from '../platforms/index.ts';
import { load, waiting } from '../storage.ts';
import type { Message } from '../types.ts';

const $ = (id: string) => document.getElementById(id)!;

function row(title: string, note: string, url?: string) {
  const item = document.createElement('li');
  const name = document.createElement(url ? 'a' : 'span');
  name.textContent = title;
  if (name instanceof HTMLAnchorElement) Object.assign(name, { href: url, target: '_blank', rel: 'noopener' });
  const small = document.createElement('small');
  small.className = 'mute';
  small.textContent = note;
  item.append(name, small);
  return item;
}

async function render() {
  const [auth, repos, solved, setup, queue] = await Promise.all([load('auth'), load('repos'), load('solved'), load('setup'), waiting()]);
  const targets = PLATFORMS.filter(p => auth && repos[p.id]).map(p => `${p.name} also syncs to ${repos[p.id]}.`);
  $('state').textContent = [solved.length ? solvedSummary(solved) : 'Solve a problem and it will show up here.', ...targets].join('\n');
  $('settings').textContent = setup === 'done' ? 'Settings' : 'Finish setup';
  $('waiting').hidden = !queue.length;
  $('queue').replaceChildren(...queue.slice(0, 5).map(s => row(s.submission.title, s.error ?? 'Syncing now')));
  $('recent').hidden = !solved.length;
  $('history').replaceChildren(...solved.slice(-5).reverse().map(s =>
    row(s.submission.title, `${s.url ? 'On GitHub' : 'Saved in this browser'}, ${new Date(s.at).toLocaleString()}`, s.url ?? s.submission.url)));
}

$('settings').addEventListener('click', () => void chrome.runtime.openOptionsPage());
$('retry').addEventListener('click', event => {
  const button = event.currentTarget as HTMLButtonElement;
  const message: Message = { type: 'retry' };
  button.disabled = true;
  void chrome.runtime.sendMessage(message).finally(() => { button.disabled = false; });
});
chrome.storage.onChanged.addListener(() => void render());
void render();
