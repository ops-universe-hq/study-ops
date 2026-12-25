import { PLATFORMS } from '../platforms/index.ts';
import { load } from '../storage.ts';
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
  const [auth, repos, queue, history] = await Promise.all([load('auth'), load('repos'), load('queue'), load('history')]);
  const targets = PLATFORMS.filter(p => repos[p.id]).map(p => `${p.name} syncs to ${repos[p.id]}.`);
  $('state').textContent = !auth ? 'Sign in with GitHub to start saving your accepted solutions.'
    : targets.join('\n') || 'Choose a repository in settings to start syncing.';
  $('settings').textContent = auth ? 'Settings' : 'Get started';
  $('settings').className = auth ? 'quiet' : '';
  $('waiting').hidden = !queue.length;
  $('queue').replaceChildren(...queue.map(job => row(job.submission.title, job.error ?? 'Syncing now')));
  $('recent').hidden = !history.length;
  $('history').replaceChildren(...history.slice(0, 5).map(h =>
    row(h.title, `${h.status === 'synced' ? 'Synced' : 'Already there'}, ${new Date(h.at).toLocaleString()}`, h.url)));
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
