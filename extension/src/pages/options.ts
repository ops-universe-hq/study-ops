import { getRepo, REPO_NAME } from '../github/api.ts';
import { connectWithToken, currentToken, finishDeviceFlow, startDeviceFlow } from '../github/auth.ts';
import { load, save } from '../storage.ts';
import { explain } from '../sync.ts';
import type { Message } from '../types.ts';

declare const GITHUB_CLIENT_ID: string;

const $ = <T extends HTMLElement = HTMLElement>(id: string) => document.getElementById(id) as T;
const LEETCODE = { origins: ['https://leetcode.com/*'] };

function status(id: string, text: string, kind: 'ok' | 'warn' | 'mute' = 'mute') {
  $(id).textContent = text;
  $(id).className = kind;
}

/** Runs a button's work with the button disabled, and shows any error next to it. */
async function busy(button: HTMLButtonElement, statusId: string, work: () => Promise<void>) {
  button.disabled = true;
  try {
    await work();
  } catch (error) {
    status(statusId, explain(error), 'warn');
  } finally {
    button.disabled = false;
  }
}

async function render() {
  const auth = await load('auth');
  $('connected').hidden = !auth;
  $('signin').hidden = !!auth;
  $('login').textContent = auth?.login ?? '';
  $('device').hidden = !GITHUB_CLIENT_ID;
  $('access').hidden = await chrome.permissions.contains(LEETCODE);
}

/** Sends anything that was solved before setup was finished. */
async function syncWaiting() {
  const message: Message = { type: 'retry' };
  await chrome.runtime.sendMessage(message);
}

$('token-form').addEventListener('submit', event => {
  event.preventDefault();
  void busy((event as SubmitEvent).submitter as HTMLButtonElement, 'auth-status', async () => {
    status('auth-status', 'Checking the token…');
    await connectWithToken($<HTMLInputElement>('token').value.trim());
    $<HTMLInputElement>('token').value = '';
    status('auth-status', '');
    await render();
    await syncWaiting();
  });
});

$('device-start').addEventListener('click', event => {
  void busy(event.currentTarget as HTMLButtonElement, 'auth-status', async () => {
    status('auth-status', '');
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

$('repo-form').addEventListener('submit', event => {
  event.preventDefault();
  void busy((event as SubmitEvent).submitter as HTMLButtonElement, 'repo-status', async () => {
    const input = $<HTMLInputElement>('repo');
    const name = input.value.trim().replace(/^https:\/\/github\.com\//, '').replace(/(\.git)?\/?$/, '');
    if (!REPO_NAME.test(name)) return status('repo-status', 'Write it as owner/repository.', 'warn');
    const token = await currentToken(GITHUB_CLIENT_ID);
    if (!token) return status('repo-status', 'Connect GitHub first.', 'warn');
    status('repo-status', 'Checking the repository…');
    const repo = await getRepo(token, name);
    if (!repo.permissions?.push) return status('repo-status', `You can't write to ${repo.full_name}.`, 'warn');
    input.value = repo.full_name;
    await save('repos', { ...(await load('repos')), leetcode: repo.full_name });
    status('repo-status', `Saved. Accepted LeetCode solutions will go to ${repo.full_name}, which is ${repo.private ? 'private' : 'public, so anyone can read them'}.`, 'ok');
    await syncWaiting();
  });
});

$('allow').addEventListener('click', () => {
  void chrome.permissions.request(LEETCODE).then(render);
});

void render();
void load('repos').then(repos => { $<HTMLInputElement>('repo').value = repos.leetcode ?? ''; });
