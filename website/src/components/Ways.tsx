import type { CSSProperties, ReactNode } from 'react';
import AppIcon, { type AppIconId } from './AppIcon';
import Logo from './Logo';
import { useInView } from '../lib/hooks';
import { tilt } from '../lib/tilt';
import { APP_VERSION, EXT_VERSION } from '../data/site';
import { to } from '../lib/url';

const at = (i: number) => ({ '--i': i }) as CSSProperties;
const Dots = () => <span className="wy-dots"><i /><i /><i /></span>;
const Lines = ({ widths }: { widths: number[] }) => <div className="wy-code">{widths.map((w, i) => <i key={i} style={{ ...at(i), width: `${w}%` }} />)}</div>;
const CURSOR = <svg className="wy-cursor" viewBox="0 0 16 16"><path d="M3 1.5v11l3-2.8 2 4.3 2-.9-2-4.2h4.2z" /></svg>;
const PUZZLE = <svg className="wy-puzzle" viewBox="0 0 24 24"><path d="M20 11h-1.5V7a2 2 0 0 0-2-2h-4V3.5a2.5 2.5 0 0 0-5 0V5h-4A2 2 0 0 0 1.5 7v3.8H3a2.7 2.7 0 0 1 0 5.4H1.5V20a2 2 0 0 0 2 2h3.8v-1.5a2.7 2.7 0 0 1 5.4 0V22h3.8a2 2 0 0 0 2-2v-4H20a2.5 2.5 0 0 0 0-5Z" /></svg>;
const OFFLINE = <svg viewBox="0 0 24 24"><path d="M2 8.5a15 15 0 0 1 20 0M5.5 12.5a10 10 0 0 1 13 0M9 16.2a5 5 0 0 1 6 0M12 20h.01M3 3l18 18" /></svg>;

// Search for a problem, click its card, and the solution opens.
const Website = () => (
  <div className="wy-win wy-web">
    <div className="wy-bar"><Dots /><span className="wy-url">study-ops</span></div>
    <div className="wy-page">
      <div className="wy-search"><b>two sum</b></div>
      <div className="wy-grid">{[0, 1, 2, 3, 4, 5].map(i => <span key={i} className={i === 1 ? 'hit' : ''}><i /><i /><em /></span>)}</div>
      <div className="wy-open"><p>Two Sum<em>Easy</em></p><Lines widths={[38, 62, 48, 70, 54, 30, 58, 44, 26]} /></div>
    </div>
    {CURSOR}
  </div>
);

// The app launches from the dock, moves through the list, and carries on with no connection.
const Desktop = () => (
  <>
    <div className="wy-win wy-app">
      <div className="wy-bar"><Dots /><b>study-ops</b></div>
      <div className="wy-panes">
        <div className="wy-side"><i className="on" /><i /><i /><i /></div>
        <div className="wy-list"><span className="wy-sel" />{[0, 1, 2, 3].map(i => <span key={i}><i /><i /></span>)}</div>
        <Lines widths={[44, 72, 56, 80, 62, 36]} />
      </div>
    </div>
    <div className="wy-chip wy-offline">{OFFLINE}Works offline</div>
    <div className="wy-dock"><i /><i /><span><Logo /></span><i /></div>
  </>
);

// A solution is accepted, the extension picks it up, and it lands in your repository.
const Extension = () => (
  <>
    <div className="wy-win wy-tab">
      <div className="wy-bar"><Dots /><span className="wy-url" />{PUZZLE}</div>
      <div className="wy-solve"><Lines widths={[50, 78, 60, 40]} /><span className="wy-ok">Accepted</span></div>
    </div>
    <div className="wy-win wy-repo">
      <div className="wy-bar"><b>your GitHub</b></div>
      <div className="wy-squares">{Array.from({ length: 28 }, (_, i) => <i key={i} className={[3, 8, 9, 13, 17, 18, 22, 25].includes(i) ? 'on' : ''} style={at(i)} />)}</div>
      <p className="wy-commit">Add Two Sum</p>
    </div>
    <div className="wy-chip wy-file">two-sum.py</div>
  </>
);

const WAYS: { id: string; title: string; text: string; state: string; live?: boolean; icons?: AppIconId[]; link: [string, string]; scene: ReactNode }[] = [
  { id: 'web', title: 'Website', text: 'Search and study every solution, with the code ready to copy.', state: 'You’re looking at it', live: true, link: ['Browse solutions', to('#solutions')], scene: <Website /> },
  { id: 'app', title: 'Desktop app', text: 'The same library offline on macOS and Windows.', state: APP_VERSION ? 'Free beta' : 'Coming soon', live: !!APP_VERSION, icons: ['mac', 'windows'], link: ['See the desktop app', to('downloads/')], scene: <Desktop /> },
  { id: 'ext', title: 'Sync extensions', text: 'Commits your accepted submissions to your own GitHub repository.', state: EXT_VERSION ? 'Free for Chrome' : 'Coming soon', live: !!EXT_VERSION, icons: ['chrome', 'firefox', 'safari'], link: ['See the extensions', to('downloads/')], scene: <Extension /> },
];

// Three looping scenes, drawn in code so they stay sharp, follow the theme and weigh almost nothing.
// The styles hold a finished picture, which is what reduced motion shows.
export default function Ways() {
  const [ref, view] = useInView<HTMLElement>();
  return (
    <section className={'band ways ' + view} id="platform" ref={ref}>
      <div className="wrap">
        <h2>One project, three ways in</h2>
        <p className="lead section-lead">Read on the web, study offline, and save what you solve to your own GitHub.</p>
        <div className="wy-cards">
          {WAYS.map((w, i) => (
            <article className={'wy-card ' + w.id} key={w.id} style={at(i)} {...tilt}>
              <div className="wy-stage" aria-hidden="true"><div className="wy-scene">{w.scene}</div></div>
              <div className="wy-text">
                <p className={'wy-state' + (w.live ? ' live' : '')}>{w.state}</p>
                <h3>{w.title}</h3>
                <p>{w.text}</p>
                <div className="wy-foot">
                  <a href={w.link[1]}>{w.link[0]}</a>
                  {w.icons && <span className="wy-icons">{w.icons.map(id => <AppIcon id={id} key={id} />)}</span>}
                </div>
              </div>
            </article>
          ))}
        </div>
      </div>
    </section>
  );
}
