import { GitHubError, type Repo } from '../github/api.ts';
import { connectWithToken, currentToken, finishDeviceFlow, startDeviceFlow } from '../github/auth.ts';
import { createRepo, listRepos, newRepoUrl } from '../github/repos.ts';
import { PLATFORMS, solvedSummary } from '../platforms/index.ts';
import { LOGOS } from '../platforms/logos.ts';
import { load, save } from '../storage.ts';
import { explain } from '../sync.ts';
import type { Message } from '../types.ts';

declare const GITHUB_CLIENT_ID: string;
declare const GITHUB_APP_SLUG: string;

const CREATE = '+';
const $ = <T extends HTMLElement = HTMLElement>(id: string) => document.getElementById(id) as T;

function status(line: HTMLElement, text: string, kind: 'ok' | 'warn' | 'mute' = 'mute') {
  line.textContent = text;
  line.className = kind;
}
const authStatus = $('auth-status');

/** Runs a control's work with it disabled, and shows any error next to it. */
async function busy(control: HTMLButtonElement | HTMLSelectElement, line: HTMLElement, work: () => Promise<void>) {
  control.disabled = true;
  try {
    await work();
  } catch (error) {
    status(line, explain(error), 'warn');
  } finally {
    control.disabled = false;
  }
}

async function blockedSites() {
  const allowed = await Promise.all(PLATFORMS.map(p => chrome.permissions.contains({ origins: [p.origin] })));
  return PLATFORMS.filter((_, i) => !allowed[i]);
}

/** Sends anything solved before GitHub was connected, and updates the count on the icon. */
async function syncWaiting() {
  const message: Message = { type: 'retry' };
  await chrome.runtime.sendMessage(message);
}

let repos: Repo[] = [];
let installed = true;

/** True until the page is closed, so the last step still looks like part of setup. */
let finishing = false;
const wantsGitHub = () => $<HTMLFormElement>('where-form').where.value === 'github';

type Step = 'where' | 'github' | 'done';
const STEPS: Step[] = ['where', 'github', 'done'];
let signingIn: AbortController | undefined;

async function go(step: Step) {
  // Leaving in the middle of signing in cancels it, so it can be started again.
  signingIn?.abort();
  finishing = step === 'done';
  if (step === 'where' && (await load('auth'))) $<HTMLFormElement>('where-form').where.value = 'github';
  await save('setup', step);
  await render();
  $(step).querySelector('h2')!.focus();
}

async function render() {
  const [auth, chosen, solved, setup] = await Promise.all([load('auth'), load('repos'), load('solved'), load('setup')]);
  for (const step of STEPS) $(step).hidden = step !== setup;
  const synced = auth ? PLATFORMS.filter(p => chosen[p.id]) : [];

  $('steps').hidden = setup === 'done' && !finishing;
  $('step-github').hidden = setup === 'where' ? !wantsGitHub() : setup === 'done' && !auth;
  const steps = [...$('steps').children];
  const at = STEPS.indexOf(setup);
  steps.forEach((item, i) => {
    item.className = i < at ? 'done' : '';
    item.querySelector('button')!.disabled = i >= at; // Finished steps lead back.
    if (i === at) item.setAttribute('aria-current', 'step');
    else item.removeAttribute('aria-current');
  });

  $('where-note').textContent = auth && !wantsGitHub() ? 'This signs you out of GitHub here.' : 'You can change this later.';
  $('restart').textContent = finishing ? 'Back to the first step' : 'Run setup again';

  $('github-title').textContent = !auth ? 'Connect GitHub' : installed ? 'Choose your repositories' : 'One more thing on GitHub';
  $('signin').hidden = !!auth;
  $('account').hidden = !auth;
  $('login').textContent = auth?.login ?? '';
  $('grant').hidden = !auth || installed;
  $('choose').hidden = !auth || !installed;
  $('github-next').textContent = synced.length ? 'Continue' : 'Skip for now';
  $('github-next').className = synced.length ? '' : 'quiet';

  $('progress-title').textContent = solved.length ? 'Your progress' : "You're ready to solve";
  $('progress-text').textContent = solved.length ? solvedSummary(solved)
    : "Solve a problem on any of these sites. When it's accepted, study-ops saves it by itself. Refresh any problem pages you already had open.";
  $('download').hidden = !solved.length;
  $('github-state').textContent = synced.length ? `${synced.map(p => `${p.name} goes to ${chosen[p.id]}`).join(', ')}.`
    : auth ? 'Connected, but no repository is chosen yet.' : 'Not connected.';
  $('github-change').textContent = synced.length ? 'Change' : auth ? 'Choose repositories' : 'Connect GitHub';

  rows.forEach(row => row.update(chosen[row.id]));
  const blocked = await blockedSites();
  $('access').hidden = !blocked.length;
  $('blocked').textContent = blocked.map(p => p.name).join(' and ');
}

/** Reads the user's repositories again. Also runs when they come back from GitHub. */
async function refresh() {
  const auth = await load('auth');
  if (auth) {
    const line = $('repos-status');
    try {
      if (!repos.length) status(line, 'Loading your repositories…');
      const access = await listRepos(auth.kind, (await currentToken(GITHUB_CLIENT_ID))!);
      ({ repos, installed } = access);
      $('missing').hidden = !access.manageUrl;
      if (access.manageUrl) $<HTMLAnchorElement>('manage').href = access.manageUrl;
      status(line, '');
    } catch (error) {
      status(line, explain(error), 'warn');
    }
  }
  await render();
}

async function signedIn() {
  status(authStatus, '');
  repos = [];
  await refresh();
  await syncWaiting();
}

/**
 * The browser only lets study-ops talk to GitHub's sign-in address if the loaded version asked for it.
 * After an update, this page can be newer than the loaded version. Reloading the extension brings them in line.
 */
async function allowGitHub() {
  const origins = ['https://github.com/login/*'];
  if (!chrome.runtime.getManifest().host_permissions?.includes(origins[0]!)) {
    await save('reopen', true);
    chrome.runtime.reload();
    return new Promise<never>(() => {}); // The reload closes this page.
  }
  // Asks only if access was taken away. This has to stay the first thing a click does.
  if (!(await chrome.permissions.request({ origins }))) throw new Error('Allow access to github.com to sign in.');
}

/** Google sign-in happens on GitHub's own page, so both buttons lead to the same GitHub account and permissions. */
function signIn(button: HTMLButtonElement, google: boolean) {
  void busy(button, authStatus, async () => {
    await allowGitHub();
    status(authStatus, '');
    const device = await startDeviceFlow(GITHUB_CLIENT_ID);
    $('user-code').textContent = device.user_code;
    $('open-github').onclick = () => {
      void navigator.clipboard.writeText(device.user_code).catch(() => {});
      window.open(device.verification_uri, '_blank', 'noopener');
    };
    $('google-hint').hidden = !google;
    $('app-signin').hidden = true;
    $('device').hidden = false;
    const { signal } = (signingIn = new AbortController());
    try {
      await finishDeviceFlow(GITHUB_CLIENT_ID, device, signal);
    } catch (error) {
      if (signal.aborted) return;
      throw error;
    } finally {
      $('app-signin').hidden = false;
      $('device').hidden = true;
    }
    await signedIn();
  });
}
$('sign-in').addEventListener('click', event => signIn(event.currentTarget as HTMLButtonElement, false));
$('sign-in-google').addEventListener('click', event => signIn(event.currentTarget as HTMLButtonElement, true));

$('token-form').addEventListener('submit', event => {
  event.preventDefault();
  void busy((event as SubmitEvent).submitter as HTMLButtonElement, authStatus, async () => {
    status(authStatus, 'Checking the token…');
    await connectWithToken($<HTMLInputElement>('token').value.trim());
    $<HTMLInputElement>('token').value = '';
    await signedIn();
  });
});

$('sign-out').addEventListener('click', () => {
  repos = [];
  void save('auth', null).then(render).then(syncWaiting);
});

function repoRow({ id, name, example, repo: suggestion, looksLike }: (typeof PLATFORMS)[number]) {
  const row = $<HTMLTemplateElement>('repo-row').content.firstElementChild!.cloneNode(true) as HTMLElement;
  const select = row.querySelector('select')!;
  const form = row.querySelector('form')!;
  const [input, isPrivate] = form.querySelectorAll('input') as unknown as [HTMLInputElement, HTMLInputElement];
  const line = row.querySelector('p')!;
  row.id = `repo-${id}`;
  select.id = `${row.id}-select`;
  Object.assign(row.querySelector('label')!, { htmlFor: select.id, textContent: name });
  input.value = suggestion;
  status(line, `Folders look like ${example}.`);
  let shown = '';

  async function choose(repo: Repo | null) {
    const { [id]: _, ...rest } = await load('repos');
    await save('repos', repo ? { ...rest, [id]: repo.full_name } : rest);
    form.hidden = true;
    if (repo) status(line, `Saved. ${repo.full_name} is ${repo.private ? 'private' : 'public, so anyone can read your solutions'}.`, 'ok');
    else status(line, `${name} solutions stay in this browser.`);
    await render();
    await syncWaiting();
  }

  select.addEventListener('change', () => {
    if (select.value === CREATE) {
      form.hidden = false;
      input.select();
      return;
    }
    void busy(select, line, () => choose(repos.find(r => r.full_name === select.value) ?? null));
  });

  form.addEventListener('submit', event => {
    event.preventDefault();
    void busy(form.querySelector('button')!, line, async () => {
      // GitHub turns spaces and other characters into dashes. Doing it here keeps the messages accurate.
      const wanted = input.value.trim().replace(/[^A-Za-z0-9._-]+/g, '-');
      status(line, 'Creating…');
      try {
        const made = await createRepo((await currentToken(GITHUB_CLIENT_ID))!, wanted, isPrivate.checked);
        repos = [...repos, made];
        await choose(made);
      } catch (error) {
        if (!(error instanceof GitHubError)) throw error;
        if (error.status === 422) return status(line, `GitHub couldn't create ${wanted}. You may already have a repository with that name.`, 'warn');
        if (error.status !== 403 && error.status !== 404) throw error;
        const link = Object.assign(document.createElement('a'), { href: newRepoUrl(wanted, isPrivate.checked), target: '_blank', rel: 'noopener', textContent: 'Create it on GitHub' });
        status(line, 'This sign-in can\'t create repositories. ', 'warn');
        line.append(link, ', then come back and pick it here.');
      }
    });
  });

  function update(saved = '') {
    const creating = select.value === CREATE && !form.hidden;
    const names = repos.map(r => r.full_name);
    if (saved && !names.includes(saved)) names.unshift(saved);
    const state = JSON.stringify([names, saved]);
    if (state === shown) return;
    shown = state;
    const group = (label: string, list: string[]) => {
      const box = Object.assign(document.createElement('optgroup'), { label });
      box.append(...list.map(n => new Option(n, n)));
      return list.length ? [box] : [];
    };
    const fits = (n: string) => looksLike.test(n.split('/')[1]!);
    select.replaceChildren(
      new Option('Only in this browser', ''),
      ...group('Suggested', names.filter(fits)),
      new Option('Create a new repository…', CREATE),
      ...group('Your repositories', names.filter(n => !fits(n))),
    );
    select.value = creating ? CREATE : saved;
  }
  return { id, row, update };
}
const rows = PLATFORMS.map(repoRow);
$('repos').append(...rows.map(r => r.row));

/** Puts a platform's logo and name into a tile. */
function tile<T extends HTMLElement>(box: T, { id, name }: (typeof PLATFORMS)[number]): T {
  const logo = document.createElementNS('http://www.w3.org/2000/svg', 'svg');
  const path = document.createElementNS('http://www.w3.org/2000/svg', 'path');
  logo.setAttribute('viewBox', '0 0 24 24');
  logo.setAttribute('aria-hidden', 'true');
  path.setAttribute('d', LOGOS[id] ?? '');
  logo.append(path);
  box.dataset.platform = id;
  box.append(logo, name);
  return box;
}
$('platforms').append(...PLATFORMS.map(p => tile(document.createElement('li'), p)));
$('sites').append(...PLATFORMS.map(p =>
  tile(Object.assign(document.createElement('a'), { href: p.start, target: '_blank', rel: 'noopener' }), p)));

$('where-form').addEventListener('change', () => void render());
$('where-form').addEventListener('submit', event => {
  event.preventDefault();
  if (wantsGitHub()) return void go('github');
  // Choosing only this browser also disconnects a GitHub account from before.
  void save('auth', null).then(() => go('done')).then(syncWaiting);
});
[...$('steps').querySelectorAll('button')].forEach((button, i) => button.addEventListener('click', () => void go(STEPS[i]!)));
$('restart').addEventListener('click', () => void go('where'));
$('back').addEventListener('click', () => void go('where'));
$('github-next').addEventListener('click', () => void go('done'));
$('github-change').addEventListener('click', () => void go('github'));

$('download').addEventListener('click', () => void load('solved').then(solved => {
  const href = URL.createObjectURL(new Blob([JSON.stringify(solved, null, 2)], { type: 'application/json' }));
  Object.assign(document.createElement('a'), { href, download: 'study-ops-solutions.json' }).click();
  setTimeout(() => URL.revokeObjectURL(href), 10_000);
}));
chrome.storage.onChanged.addListener(() => void render());

$('allow').addEventListener('click', () => {
  void chrome.permissions.request({ origins: PLATFORMS.map(p => p.origin) }).then(render);
});

// Until the GitHub App is registered, a token is the only way in.
$('app-signin').hidden = !GITHUB_CLIENT_ID;
$<HTMLDetailsElement>('manual').open = !GITHUB_CLIENT_ID;
$<HTMLAnchorElement>('install').href = `https://github.com/apps/${GITHUB_APP_SLUG}/installations/new`;
window.addEventListener('focus', () => void refresh());
void load('auth').then(auth => {
  if (auth) $<HTMLFormElement>('where-form').where.value = 'github';
  return render();
}).then(refresh);
