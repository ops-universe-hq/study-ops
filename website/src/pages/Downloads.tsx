import AppIcon from '../components/AppIcon';
import AppPreview from '../components/AppPreview';
import InstallGuide from '../components/InstallGuide';
import Machine from '../components/Machine';
import notes from '../data/generated/notes.json';
import { AI_POINTS, APP_VERSION, BROWSERS, EXT_RELEASE_PAGE, EXT_VERSION, RELEASE_PAGE, REPO, SYNC_STEPS, SYSTEMS, TOTAL, download, extDownload } from '../data/site';
import { browserName, useInBrowser, useOS } from '../lib/hooks';
import { to } from '../lib/url';

const SOON = 'Coming soon';
// What can be downloaded today comes before what is coming soon, for the cards and for the two sections.
const ready = (b: (typeof BROWSERS)[number]) => !!(EXT_VERSION && b.zip);
const CARDS = [...BROWSERS].sort((a, b) => Number(ready(b)) - Number(ready(a)));
const EXTENSION_FIRST = !!EXT_VERSION && !APP_VERSION;

type Notes = { version: string; intro: string; items: string[] } | null;
const NOTES = notes as { desktop: Notes; extension: Notes };

/** What's new in a release: the same words as its notes on GitHub, and the same layout for every app. */
function WhatsNew({ notes: n, page }: { notes: Notes; page: string }) {
  return n && (
    <details className="dl-help" open>
      <summary>What's new in {n.version}</summary>
      <p>{n.intro}</p>
      <ul>{n.items.map(t => <li key={t}>{t.split('**').map((s, i) => (i % 2 ? <b key={i}>{s}</b> : s))}</li>)}</ul>
      <p><a href={page}>Full release notes on GitHub</a></p>
    </details>
  );
}

export default function Downloads() {
  const { os, arch } = useOS();
  const br = useInBrowser() ? browserName() : null;
  const system = SYSTEMS.find(s => s.id === os);
  // Safari and Firefox don't say which chip a Mac has, so nothing is marked there.
  const mine = os === 'windows' ? 'win-exe' : os === 'mac' && arch ? `mac-${arch}` : null;
  // The one to offer first. With the chip unknown, the button leads to the list instead of guessing.
  const build = system?.builds.find(b => b.id === mine);
  const desktop = (
    <section className="band" id="desktop"><div className="wrap">
      <h2>Desktop app</h2>
      <div className="dl-systems">
        {SYSTEMS.map(s => (
          <div className="dl-system" key={s.id}>
            <Machine id={s.id} />
            <h3><AppIcon id={s.id} />{s.name}</h3>
            <p className="muted">{s.needs}</p>
            <ul>
              {s.builds.map(b => (
                <li key={b.id} className={b.id === mine ? 'mine' : ''}>
                  <span><b>{b.name}</b><small>{b.note}</small></span>
                  {b.id === mine && <em className="dl-you">Your computer</em>}
                  {APP_VERSION
                    ? <a className="btn ghost" href={download(b.asset)} aria-label={`Download for ${s.name}, ${b.name}`}>Download {b.file}</a>
                    : <><code>{b.file}</code><span className="dl-soon">{SOON}</span></>}
                </li>
              ))}
            </ul>
          </div>
        ))}
      </div>
      <WhatsNew notes={NOTES.desktop} page={RELEASE_PAGE} />
      {APP_VERSION && (
        <details className="dl-help" open>
          <summary>Opening it the first time</summary>
          <p>These builds aren't signed with a paid developer certificate yet, so your computer warns you once. Only continue if you downloaded the app from this page.</p>
          <p><b>Mac:</b> drag study-ops to Applications and open it. When macOS stops it, close the message, open <b>System Settings</b>, then <b>Privacy &amp; Security</b>, scroll down and choose <b>Open Anyway</b>.</p>
          <p><b>Windows:</b> if SmartScreen appears, choose <b>More info</b>, then <b>Run anyway</b>.</p>
        </details>
      )}
      <details className="dl-help">
        <summary>Which Mac do I have?</summary>
        <p>Open the Apple menu and choose <b>About This Mac</b>. If it lists a <b>Chip</b> such as Apple M3, pick Apple silicon. If it lists a <b>Processor</b> made by Intel, pick Intel.</p>
      </details>
    </div></section>
  );
  const extension = (
    <section className="dl-ext band"><div className="wrap">
      <div className="dl-split">
        <div>
          <h2>Solve it once. Keep it in your repository.</h2>
          <p className="lead">The browser extension saves each accepted submission to your own GitHub repository.</p>
          <ol className="dl-steps">{SYNC_STEPS.map(t => <li key={t}>{t}</li>)}</ol>
          {EXT_VERSION && <p className="fine">Version {EXT_VERSION}, free. <a href={EXT_RELEASE_PAGE}>Release notes</a></p>}
        </div>
        <div className="dl-sync" role="img" aria-label="Example: an accepted submission becomes a commit in your GitHub repository">
          <div className="ds-page" aria-hidden="true">
            <p className="ds-bar"><i /><i /><i /><span>leetcode.com</span></p>
            <p className="ds-ok">Accepted</p>
            <pre>{'class Solution:\n    def twoSum(self, nums, target):\n        seen = {}\n        for i, n in enumerate(nums):\n            if target - n in seen:\n                return [seen[target - n], i]\n            seen[n] = i'}</pre>
          </div>
          <div className="ds-commit" aria-hidden="true">
            <svg viewBox="0 0 24 24"><path d="M12 3v5m0 8v5M12 8a4 4 0 1 0 0 8 4 4 0 0 0 0-8Z" /></svg>
            <span><b>Add 1. Two Sum in Python</b><small>you/solutions · just now</small></span>
          </div>
        </div>
      </div>
      <ul className="dl-browsers">
        {CARDS.map(b => (
          <li key={b.id} className={b.id === br ? 'mine' : ''}>
            <AppIcon id={b.id} />
            <h3>{b.name}</h3>
            <p>{ready(b) ? 'From a ZIP file for now. The store version is coming.' : b.text}</p>
            {ready(b) ? <a className="btn ghost" href={extDownload(b.zip!)} aria-label={`Download for ${b.name}`}>Download .zip</a> : <span className="dl-soon">{SOON}</span>}
            {b.id === br && <em className="dl-you">Your browser</em>}
          </li>
        ))}
      </ul>
      {EXT_VERSION && <InstallGuide />}
      <WhatsNew notes={NOTES.extension} page={EXT_RELEASE_PAGE} />
    </div></section>
  );
  return (
    <main className="dl">
      <section className="dl-hero band"><div className="wrap">
        <h1>Every solution, one keystroke away</h1>
        <p className="lead">The study-ops desktop app for macOS and Windows. Search, read and save solutions offline. It launches as a free beta.</p>
        <div className="dl-cta">
          {system && APP_VERSION && <a className="btn primary btn-lg" href={build ? download(build.asset) : to('downloads/#desktop')}><AppIcon id={system.id} />Download for {system.name}</a>}
          {system && !APP_VERSION && <button type="button" className="btn primary btn-lg" disabled><AppIcon id={system.id} />{system.name} app: coming soon</button>}
          <a className={'btn btn-lg ' + (system ? 'ghost' : 'primary')} href={to('#solutions')}>Browse {TOTAL.toLocaleString('en-US')} solutions on the web</a>
        </div>
        <p className="fine">{APP_VERSION ? <>Version {APP_VERSION}, free. <a href={RELEASE_PAGE}>Release notes</a></> : system ? <>Not ready to download yet. <a href={REPO}>Follow progress on GitHub</a>.</> : <>The app is for Mac and Windows computers and isn't out yet. <a href={REPO}>Follow progress on GitHub</a>.</>}</p>
        <div className="dl-stage"><AppPreview windows={os === 'windows'} /></div>
      </div></section>

      {EXTENSION_FIRST ? <>{extension}{desktop}</> : <>{desktop}{extension}</>}

      <section className="band"><div className="wrap dl-ai">
        <div>
          <h2>AI assistant</h2>
          <p className="lead">Helps you solve problems with AI, using your own API key.</p>
          <p className="dl-price">Included in Pro and Teams</p>
          <a className="btn ghost" href={to('pricing/')}>See the plans</a>
          <p className="fine">Made for practice and learning. Many platforms do not allow AI help during rated contests, so it is not meant for live contests.</p>
        </div>
        <dl>{AI_POINTS.map(([t, d]) => <div key={t}><dt>{t}</dt><dd>{d}</dd></div>)}</dl>
      </div></section>
      <p className="wrap fine dl-marks">macOS, Windows, Chrome, Firefox and Safari are trademarks of their owners. study-ops isn't affiliated with them.</p>
    </main>
  );
}
