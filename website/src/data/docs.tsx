import type { ReactNode } from 'react';
import { Code, Note, Tab, Tabs } from '../components/DocParts';
import { LIVE, to } from '../lib/url';
import { APP_VERSION, COVERED, EXT_VERSION, REPO, SYSTEMS, TIERS, TOTAL, TRIAL_DAYS } from './site';
import { ON_SALE } from './payments';

// The documentation: one entry per page, in reading order. Use plain elements and the parts from DocParts, with the
// words inside them, because the search on these pages reads the text out of them.
// When you change what a page says, set its `updated` date too.
export interface Doc { slug: string; group: string; title: string; about: string; updated: string; sections: [heading: string, body: ReactNode][] }

/** The address of a documentation page. The first page has no name of its own. */
export const docPath = (slug: string) => `docs/${slug && `${slug}/`}`;
const at = (slug: string, spot = '') => to(docPath(slug) + spot);
const downloads = <a href={to('downloads/')}>Downloads page</a>;
const usd = (n: number) => `$${n}`, inr = (n: number) => `₹${n.toLocaleString('en-IN')}`;
const API = 'https://ops-universe-hq.github.io/study-ops/api/v1/';

const shortcuts = (key: string) => <table>
  <thead><tr><th>Keys</th><th>What they do</th></tr></thead>
  <tbody>
    <tr><td><kbd>{key}</kbd> <kbd>K</kbd></td><td>Search or jump to anything</td></tr>
    <tr><td><kbd>↑</kbd> <kbd>↓</kbd></td><td>Move through the list</td></tr>
    <tr><td><kbd>/</kbd></td><td>Filter the list</td></tr>
    <tr><td><kbd>1</kbd> to <kbd>4</kbd></td><td>Switch the solution’s language</td></tr>
    <tr><td><kbd>C</kbd></td><td>Copy the code</td></tr>
    <tr><td><kbd>S</kbd></td><td>Save or unsave the problem</td></tr>
    <tr><td><kbd>A</kbd></td><td>Ask the assistant</td></tr>
    <tr><td><kbd>?</kbd></td><td>Show every shortcut</td></tr>
  </tbody>
</table>;

export const DOCS: Doc[] = [
  {
    slug: '', group: 'Get started', title: 'What study-ops is', about: 'One home for solved coding problems, and tools that save your own.', updated: '2026-12-29',
    sections: [
      ['The idea', <>
        <p>If you practise coding problems, your work ends up scattered: solutions on one site, explanations on another, and your progress on each site separately. study-ops brings it together.</p>
        <ul>
          <li><b>The library</b> has {TOTAL.toLocaleString('en-US')} solved problems from {COVERED}. It is free and open source.</li>
          <li><b>The browser extension</b> saves each solution you get accepted, and can add it to your own GitHub repository.</li>
          <li><b>The desktop app</b> gives you the whole library offline, on macOS and Windows.</li>
          <li><b>The AI assistant</b>, inside the desktop app, explains problems and shows worked solutions. It is part of the paid plans.</li>
        </ul>
      </>],
      ['How it helps you', <>
        <p><b>If you are learning or preparing for interviews:</b> look a problem up by name, topic or difficulty, and read the code in one place. Your own accepted solutions are kept without any copying and pasting.</p>
        <p><b>If you are a developer:</b> your practice becomes a GitHub repository with one folder per problem. You can also build on the library with the <a href={at('json-api')}>JSON API</a>, or <a href={at('contribute')}>contribute</a>.</p>
      </>],
      ['Where to start', <table>
        <thead><tr><th>I want to</th><th>Go to</th></tr></thead>
        <tbody>
          <tr><td>Find a solution</td><td><a href={at('library')}>Find and read solutions</a></td></tr>
          <tr><td>Save the problems I solve</td><td><a href={at('install-extension')}>Install the extension</a></td></tr>
          <tr><td>Read the library offline on a Mac</td><td><a href={at('install-mac')}>Install on a Mac</a></td></tr>
          <tr><td>Read the library offline on Windows</td><td><a href={at('install-windows')}>Install on Windows</a></td></tr>
        </tbody>
      </table>],
    ],
  },
  {
    slug: 'library', group: 'Get started', title: 'Find and read solutions', about: 'Search and filter the library on the website. No account needed.', updated: '2026-12-29',
    sections: [
      ['Search', <>
        <p>Use the search box on the <a href={to()}>home page</a>. Type a problem’s name to go straight to it.</p>
        <Note kind="tip">Press <kbd>Ctrl</kbd> <kbd>K</kbd> (<kbd>⌘</kbd> <kbd>K</kbd> on a Mac) to search from any page.</Note>
      </>],
      ['Filter', <p>Under <a href={to('#solutions')}>Solutions</a>, pick a platform, then narrow the list with the filters, such as topic, difficulty, language and time complexity. The labels above the list show what is switched on. Choose one to remove it, or <b>Clear all</b>.</p>],
      ['Read a problem', <>
        <p>Each problem page shows the code, with a tab for each language it is solved in, and a link to the problem on its own site.</p>
        <p>Written explanations are still being added, so many problems have only the code for now. Problem statements are not copied here, because they belong to each platform.</p>
      </>],
      ['Something missing or wrong?', <p><a href={`${REPO}/issues/new?template=new-problem.yml`}>Suggest a problem on GitHub</a>, or <a href={to('contact/')}>tell us</a> about a solution that is wrong.</p>],
    ],
  },
  {
    slug: 'install-extension', group: 'Browser extension', title: 'Install the extension', about: 'Add study-ops sync to Chrome. You only do this once.', updated: '2026-12-29',
    sections: [
      ['Before you start', <p>study-ops sync{EXT_VERSION && ` ${EXT_VERSION}`} works in Chrome, Brave and other Chromium browsers on a computer. It isn’t in the browser stores yet, so you add it by hand. It works on LeetCode, GeeksforGeeks, HackerRank and CodeChef.</p>],
      ['Add it to Chrome', <>
        <ol>
          <li><b>Download the ZIP file</b> from the <a href={to('downloads/#install')}>Downloads page</a>.</li>
          <li><b>Unzip it</b> into a folder you will keep. The browser runs the extension from there, so don’t delete it.</li>
          <li><b>Open the extensions page.</b> Copy this address into the address bar and press Enter:<Code>chrome://extensions</Code></li>
          <li><b>Turn on Developer mode</b>, a switch on that page.</li>
          <li><b>Choose Load unpacked</b> and pick the folder you unzipped.</li>
        </ol>
        <p>In Brave and other Chromium browsers, follow the steps for Chrome.</p>
        <p>Setup opens by itself when it is installed.</p>
      </>],
      ['Finish setup', <>
        <ol>
          <li>Choose where to save. <b>Only in this browser</b> works right away with no account. <b>In this browser and on GitHub</b> also <a href={at('github-sync')}>saves to your repository</a>.</li>
          <li>Solve a problem as you normally do. When it is accepted, a message in the corner of the page says it was saved.</li>
        </ol>
        <p>Finishing setup also <a href={at('past-solutions')}>brings in what you solved before</a>.</p>
      </>],
      ['Firefox and Safari', <p>In Firefox 140 or later you can try it out: open <code>about:debugging#/runtime/this-firefox</code>, choose <b>Load Temporary Add-on</b> and pick the Firefox ZIP from the <a href={`${REPO}/releases`}>release on GitHub</a>. Firefox removes it when it closes. Safari is planned.</p>],
    ],
  },
  {
    slug: 'github-sync', group: 'Browser extension', title: 'Save to GitHub', about: 'Add every accepted solution to a repository you own.', updated: '2026-12-29',
    sections: [
      ['Connect GitHub', <>
        <p>Choose <b>In this browser and on GitHub</b> during setup, or <b>Connect GitHub</b> in the extension’s settings at any time.</p>
        <ol>
          <li>Choose <b>Continue with GitHub</b>, or <b>Continue with Google</b> if that is how you sign in to GitHub.</li>
          <li>Choose <b>Copy code and open GitHub</b>, then enter the code there and approve.</li>
          <li>Choose which repositories study-ops may use. Pick all of them if you want it to create new ones for you.</li>
          <li>Back in the extension, pick or create a repository for each site you use.</li>
        </ol>
        <p>Solutions you already saved for those sites are added too.</p>
      </>],
      ['How your repository looks', <>
        <p>Several sites can share one repository. Each site gets its own folder, with one folder per problem inside:</p>
        <Code>{'LeetCode/\nHackerRank/\nGeeksforGeeks/\nCodeChef/'}</Code>
        <p>Every problem has your code and a short page with its link, difficulty and topics. Files that are already in the repository are never changed.</p>
      </>],
      ['If you’re offline', <p>Solutions that GitHub can’t take right away wait in the browser and are added later.</p>],
      ['Use an access token instead', <p>If you would rather not use the sign-in, open <b>Use an access token instead</b>. Create a <a href="https://github.com/settings/personal-access-tokens/new">fine-grained token</a> for only your solutions repositories, with the <b>Contents</b> permission set to read and write.</p>],
      ['Disconnect', <p>Choose <b>Sign out</b> in the extension’s settings. To end the access on GitHub too, revoke it under <a href="https://github.com/settings/apps/authorizations">Authorized GitHub Apps</a>, or delete the token if you made one.</p>],
    ],
  },
  {
    slug: 'past-solutions', group: 'Browser extension', title: 'Bring in past solutions', about: 'Import what you solved before you installed the extension.', updated: '2026-12-29',
    sections: [
      ['How it works', <>
        <p>When you finish setup, the extension reads your newest accepted solution to each problem, from every site you are signed in to in this browser. You see a progress bar for each site.</p>
        <p>It may open a tab for a site in the background, and closes it when it is done.</p>
      </>],
      ['Run it again', <p>Choose <b>Refresh</b> in the extension’s popup or settings. It only reads what is missing.</p>],
      ['How long it takes', <><p>On LeetCode, 1,000 problems take about half an hour or more, because the extension asks at a gentle pace.</p><Note kind="tip">You can close the settings page, but keep the browser open. If the browser closes, the import carries on next time.</Note></>],
      ['Stop it', <p>You can stop one site or all of them. What was read so far is kept.</p>],
    ],
  },
  {
    slug: 'extension-help', group: 'Browser extension', title: 'Update and fix problems', about: 'Get the newest version, keep your solutions safe, and solve common problems.', updated: '2026-12-29',
    sections: [
      ['Update it', <>
        <p>The extension checks for a new version about once a day and tells you when there is one.</p>
        <ol>
          <li>Download the new ZIP and unzip it over the same folder.</li>
          <li>Press <b>Reload</b> in the extension’s notice, or the reload button on the extensions page.</li>
          <li>Refresh any problem pages you have open.</li>
        </ol>
        <Note kind="danger"><b>Don’t remove the old version first.</b> That deletes the solutions saved in your browser.</Note>
      </>],
      ['Keep a copy of your solutions', <p>Choose <b>Download my solutions</b> in the extension’s settings. Do this before you remove the extension, because removing it deletes everything it saved in the browser. What is on GitHub stays there.</p>],
      ['A solution wasn’t saved', <ul>
        <li>Check that it was <b>accepted</b>. Wrong answers are not saved.</li>
        <li>Submissions made during a contest are not saved.</li>
        <li>If settings shows <b>Allow access to your coding sites</b>, choose <b>Allow access</b>.</li>
        <li>After installing or updating, refresh the problem page before you submit.</li>
        <li>Choose <b>Refresh</b> to bring in anything that was missed.</li>
      </ul>],
      ['Your privacy', <p>study-ops has no server for the extension and never receives your solutions. They leave your browser only if you connect GitHub, and then go straight to your repository. Read the <a href={`${REPO}/blob/main/extension/PRIVACY.md`}>extension’s privacy policy</a>.</p>],
    ],
  },
  {
    slug: 'install-mac', group: 'Desktop app', title: 'Install on a Mac', about: 'Pick the right download, and open the app past the macOS warning.', updated: '2026-12-29',
    sections: [
      ['Pick your download', <>
        <p>You need macOS 12 or later. Open the Apple menu and choose <b>About This Mac</b> to see which one you have:</p>
        <table>
          <thead><tr><th>It says</th><th>Download</th></tr></thead>
          <tbody>{SYSTEMS[0].builds.map(b => <tr key={b.id}><td>{b.id === 'mac-arm' ? 'Chip: Apple M1, M2 or another M-series' : 'Processor: Intel'}</td><td>{b.name} (<code>{b.asset}</code>)</td></tr>)}</tbody>
        </table>
        <p>Both are on the {downloads}{APP_VERSION && `. The newest version is ${APP_VERSION}`}.</p>
      </>],
      ['Install it', <ol>
        <li>Open the <code>.dmg</code> file you downloaded.</li>
        <li>Drag study-ops to <b>Applications</b>.</li>
        <li>Open study-ops from Applications.</li>
      </ol>],
      ['Open it the first time', <>
        <p>The app isn’t signed with a paid Apple developer certificate yet, so macOS stops it once.</p>
        <Note kind="warning">Only continue if you downloaded it from the {downloads}.</Note>
        <ol>
          <li>Close the warning.</li>
          <li>Open <b>System Settings → Privacy &amp; Security</b>.</li>
          <li>Scroll down and choose <b>Open Anyway</b>.</li>
        </ol>
      </>],
    ],
  },
  {
    slug: 'install-windows', group: 'Desktop app', title: 'Install on Windows', about: 'Install the app, and open it past the SmartScreen warning.', updated: '2026-12-29',
    sections: [
      ['Pick your download', <>
        <p>You need 64-bit Windows 10 or 11. Both files are on the {downloads}{APP_VERSION && `. The newest version is ${APP_VERSION}`}.</p>
        <table>
          <thead><tr><th>Your computer</th><th>Download</th></tr></thead>
          <tbody>
            <tr><td>Your own. No administrator rights needed</td><td><code>study-ops-windows.exe</code></td></tr>
            <tr><td>Managed by a school or company</td><td><code>study-ops-windows.msi</code></td></tr>
          </tbody>
        </table>
      </>],
      ['Install it', <p>Open the file you downloaded and follow the steps.</p>],
      ['If Windows warns you', <>
        <p>The app isn’t signed with a paid certificate yet, so SmartScreen may appear.</p>
        <Note kind="warning">Only continue if you downloaded it from the {downloads}.</Note>
        <ol><li>Choose <b>More info</b>.</li><li>Choose <b>Run anyway</b>.</li></ol>
      </>],
    ],
  },
  {
    slug: 'desktop-app', group: 'Desktop app', title: 'Use and update the app', about: 'Read offline, save problems, get new solutions and update.', updated: '2026-12-29',
    sections: [
      ['Read offline', <p>The whole library is inside the app, so you can search, filter and read without a connection. It follows your system’s light or dark theme, or you can pick one.</p>],
      ['Save problems', <p>Press <kbd>S</kbd> to save the problem you are reading and come back to it later. Saved problems stay on your computer.</p>],
      ['Get new solutions and updates', <>
        <p>Choose <b>Check for new solutions and updates</b> in the sidebar.</p>
        <ul>
          <li>New solutions are added without installing anything.</li>
          <li>If there is a new version of the app, choose <b>Update and restart</b>. The app checks that the update is genuine before installing it.</li>
        </ul>
        <Note>The app never checks by itself.</Note>
      </>],
      ['Keyboard shortcuts', <Tabs label="Your system">
        <Tab name="Mac">{shortcuts('⌘')}</Tab>
        <Tab name="Windows">{shortcuts('Ctrl')}</Tab>
      </Tabs>],
    ],
  },
  {
    slug: 'ai-assistant', group: 'AI and plans', title: 'AI assistant', about: 'Get hints, explanations and worked solutions in the desktop app.', updated: '2026-12-29',
    sections: [
      ['What it does', <>
        <p>Open a problem in the desktop app and press <kbd>A</kbd>. You can ask for a hint, an explanation of the approach or a full worked solution, then ask follow-up questions.</p>
        <p>It <b>never submits anything</b> for you.</p>
        <Note kind="warning">AI answers can be wrong, so check them.</Note>
      </>],
      ['Unlock it', <p>The assistant is a paid add-on, included in Pro and Teams. You paste a licence key once, and the app checks it on your computer with no account. {ON_SALE ? <>See <a href={at('plans')}>plans</a>.</> : <>The plans <a href={at('plans')}>aren’t on sale yet</a>.</>}</p>],
      ['Connect an AI', <>
        <p>study-ops doesn’t come with an AI of its own. You connect one that you already use:</p>
        <table>
          <thead><tr><th>Kind</th><th>Which</th><th>Cost</th></tr></thead>
          <tbody>
            <tr><td>Already on your computer</td><td>Claude Code, Codex, Antigravity CLI, Grok Build CLI</td><td>Counts towards that account’s limits</td></tr>
            <tr><td>Local models</td><td>Ollama, LM Studio, or a server that follows OpenAI’s API</td><td>Free, and nothing leaves your computer</td></tr>
            <tr><td>Your API key</td><td>Anthropic, OpenAI, Google Gemini, xAI, Mistral, DeepSeek, OpenRouter</td><td>The provider bills you directly</td></tr>
          </tbody>
        </table>
      </>],
      ['Your keys and conversations', <p>API keys are kept in macOS Keychain or Windows Credential Manager, and are sent only to that provider. Conversations are not saved: they are gone when you close the app.</p>],
    ],
  },
  {
    slug: 'plans', group: 'AI and plans', title: 'Plans and pricing', about: 'What is free, and what Pro and Teams add.', updated: '2026-12-29',
    sections: [
      ['Compare the plans', <>
        {!ON_SALE && <Note>Pro and Teams aren’t on sale yet. These are the launch prices.</Note>}
        <table>
          <thead><tr><th>Plan</th><th>US dollars</th><th>In India</th></tr></thead>
          <tbody>{TIERS.map(t => {
            const price = (c: 'USD' | 'INR', f: (n: number) => string) => t.prices[c].month ? `${f(t.prices[c].month)} a month or ${f(t.prices[c].year!)} a year` : 'Free';
            return <tr key={t.id}><td><b>{t.name}</b>{t.perPerson && ', per person'}</td><td>{price('USD', usd)}</td><td>{price('INR', inr)}</td></tr>;
          })}</tbody>
        </table>
        <p>Pro {ON_SALE ? 'starts' : 'will start'} with a {TRIAL_DAYS}-day free trial. See the <a href={to('pricing/')}>Pricing page</a>.</p>
      </>],
      ...TIERS.map(t => [`${t.name}`, <ul>{t.items.map(i => <li key={i}>{i}</li>)}</ul>] as [string, ReactNode]),
    ],
  },
  {
    slug: 'json-api', group: 'For developers', title: 'JSON API', about: 'The whole library as JSON. Free, with no key.', updated: '2026-12-29',
    sections: [
      ['Addresses', <>
        <p>Every address starts with <code>{API}</code></p>
        <table>
          <thead><tr><th>File</th><th>What it holds</th></tr></thead>
          <tbody>
            <tr><td><code>index.json</code></td><td>How many problems there are, by platform and language</td></tr>
            <tr><td><code>problems.json</code></td><td>Every problem’s details, without the code</td></tr>
            <tr><td><code>{'problems/{id}.json'}</code></td><td>One problem’s details, its approach and all its solutions</td></tr>
          </tbody>
        </table>
      </>],
      ['Example', <Code>{`const api = '${API}';
const { problems } = await (await fetch(api + 'problems.json')).json();
const easy = problems.filter(p => p.difficulty === 'Easy');

const problem = await (await fetch(\`\${api}problems/\${easy[0].id}.json\`)).json();
console.log(problem.title, problem.solutions[0].code);`}</Code>],
      ['Good to know', <ul>
        <li>These are plain files, so there is no search on the server. Load <code>problems.json</code> once and filter it yourself.</li>
        <li>Many fields are empty, because most problems have no summary or complexity yet.</li>
        <li>The code is under the MIT license, so keep the license notice when you reuse it.</li>
        <li>Every field is listed in the <a href={`${REPO}/blob/main/docs/API.md`}>API guide on GitHub</a>.</li>
      </ul>],
    ],
  },
  {
    slug: 'contribute', group: 'For developers', title: 'Contribute and build', about: 'Add solutions, or run study-ops from its source code.', updated: '2026-12-29',
    sections: [
      ['Add a solution', <p>Every problem is a folder in <a href={`${REPO}/tree/main/solutions`}>the public repository</a>. New problems, other languages and clearer explanations are all welcome. The <a href={`${REPO}/blob/main/CONTRIBUTING.md`}>contributing guide</a> covers the folder layout and checks.</p>],
      ['Run the website', <><p>You need Git and Node.js 20 or later.</p><Code>{`git clone ${REPO}.git\ncd study-ops/website\nnpm install\nnpm run dev`}</Code></>],
      ['Run the desktop app', <><p>You need Node.js 24 or later, Rust, and the <a href="https://v2.tauri.app/start/prerequisites/">Tauri prerequisites</a>. From the <code>study-ops</code> folder:</p><Code>{'cd desktop\nnpm install\nnpm run app'}</Code></>],
      ['Build the extension', <><p>You need Node.js 24 or later. From the <code>study-ops</code> folder:</p><Code>{'cd extension\nnpm install\nnpm run build'}</Code><p>Then load <code>extension/dist/chrome</code> as described in <a href={at('install-extension')}>Install the extension</a>.</p></>],
      ['Get help', <p><a href={`${REPO}/issues`}>Open an issue on GitHub</a>, or use the <a href={to('contact/')}>contact form</a>. The live site is at <a href={LIVE}>{LIVE.replace(/^https:\/\/|\/$/g, '')}</a>.</p>],
    ],
  },
];
export const GROUPS = [...new Set(DOCS.map(d => d.group))];
