import { getRepo, REPO_NAME } from '../github/api.ts';
import { connectWithToken, currentToken, finishDeviceFlow, startDeviceFlow } from '../github/auth.ts';
import { PLATFORMS } from '../platforms/index.ts';
import { load, save } from '../storage.ts';
import { explain } from '../sync.ts';
import type { Message } from '../types.ts';

declare const GITHUB_CLIENT_ID: string;

const $ = <T extends HTMLElement = HTMLElement>(id: string) => document.getElementById(id) as T;

function status(line: HTMLElement, text: string, kind: 'ok' | 'warn' | 'mute' = 'mute') {
  line.textContent = text;
  line.className = kind;
}
const authStatus = $('auth-status');

/** Runs a button's work with the button disabled, and shows any error next to it. */
async function busy(button: HTMLButtonElement, line: HTMLElement, work: () => Promise<void>) {
  button.disabled = true;
  try {
    await work();
  } catch (error) {
    status(line, explain(error), 'warn');
  } finally {
    button.disabled = false;
  }
}

async function blockedSites() {
  const allowed = await Promise.all(PLATFORMS.map(p => chrome.permissions.contains({ origins: [p.origin] })));
  return PLATFORMS.filter((_, i) => !allowed[i]);
}

async function render() {
  const auth = await load('auth');
  $('connected').hidden = !auth;
  $('signin').hidden = !!auth;
  $('login').textContent = auth?.login ?? '';
  $('device').hidden = !GITHUB_CLIENT_ID;
  const blocked = await blockedSites();
  $('access').hidden = !blocked.length;
  $('blocked').textContent = blocked.map(p => p.name).join(' and ');
}

/** Sends anything that was solved before setup was finished. */
async function syncWaiting() {
  const message: Message = { type: 'retry' };
  await chrome.runtime.sendMessage(message);
}

$('token-form').addEventListener('submit', event => {
  event.preventDefault();
  void busy((event as SubmitEvent).submitter as HTMLButtonElement, authStatus, async () => {
    status(authStatus, 'Checking the token…');
    await connectWithToken($<HTMLInputElement>('token').value.trim());
    $<HTMLInputElement>('token').value = '';
    status(authStatus, '');
    await render();
    await syncWaiting();
  });
});

$('device-start').addEventListener('click', event => {
  void busy(event.currentTarget as HTMLButtonElement, authStatus, async () => {
    status(authStatus, '');
    const device = await startDeviceFlow(GITHUB_CLIENT_ID);
    $('user-code').textContent = device.user_code;
    const link = $<HTMLAnchorElement>('verify');
    link.href = link.textContent = device.verification_uri;
    $('device-code').hidden = false;
    try {
      await finishDeviceFlow(GITHUB_CLIENT_ID, device);
    } finally {
      $('device-code').hidden = true;
    }
    await render();
    await syncWaiting();
  });
});

$('disconnect').addEventListener('click', () => {
  void save('auth', null).then(render);
});

function repoRow({ id, name, example }: (typeof PLATFORMS)[number], saved = '') {
  const form = $<HTMLTemplateElement>('repo-row').content.firstElementChild!.cloneNode(true) as HTMLFormElement;
  const input = form.querySelector('input')!;
  const line = form.querySelector('p')!;
  form.id = `repo-${id}`;
  input.id = `${form.id}-name`;
  input.value = saved;
  Object.assign(form.querySelector('label')!, { htmlFor: input.id, textContent: name });
  status(line, `Folders look like ${example}.`);

  form.addEventListener('submit', event => {
    event.preventDefault();
    void busy(form.querySelector('button')!, line, async () => {
      const repo = input.value.trim().replace(/^https:\/\/github\.com\//, '').replace(/(\.git)?\/?$/, '');
      if (!repo) {
        const { [id]: _, ...rest } = await load('repos');
        await save('repos', rest);
        return status(line, `${name} won't sync.`, 'ok');
      }
      if (!REPO_NAME.test(repo)) return status(line, 'Write it as owner/repository.', 'warn');
      const token = await currentToken(GITHUB_CLIENT_ID);
      if (!token) return status(line, 'Connect GitHub first.', 'warn');
      status(line, 'Checking the repository…');
      const found = await getRepo(token, repo);
      if (!found.permissions?.push) return status(line, `You can't write to ${found.full_name}.`, 'warn');
      input.value = found.full_name;
      await save('repos', { ...(await load('repos')), [id]: found.full_name });
      status(line, `Saved. ${found.full_name} is ${found.private ? 'private' : 'public, so anyone can read your solutions'}.`, 'ok');
      await syncWaiting();
    });
  });
  return form;
}

$('allow').addEventListener('click', () => {
  void chrome.permissions.request({ origins: PLATFORMS.map(p => p.origin) }).then(render);
});

void render();
void load('repos').then(repos => { $('repos').replaceChildren(...PLATFORMS.map(p => repoRow(p, repos[p.id]))); });
