import { toTop } from './BackToTop';
import CodeCards from './CodeCards';
import CountUp from './CountUp';
import Logo from './Logo';
import ThemeToggle from './ThemeToggle';
import { SHOW_POLICIES } from '../data/policies';
import { LANGS, PLATFORMS, REPO, TOTAL } from '../data/site';
import { EMPTY, type Filters } from '../lib/filters';
import type { ThemeMode } from '../lib/hooks';
import { tilt } from '../lib/tilt';

interface Props { theme: ThemeMode; setTheme: (m: ThemeMode) => void; setFilters: (f: Filters) => void }

const GH = <svg viewBox="0 0 16 16" aria-hidden="true"><path d="M8 0C3.58 0 0 3.58 0 8c0 3.54 2.29 6.53 5.47 7.59.4.07.55-.17.55-.38v-1.33c-2.23.48-2.7-1.07-2.7-1.07-.36-.92-.89-1.17-.89-1.17-.73-.5.06-.49.06-.49.8.06 1.23.83 1.23.83.72 1.22 1.87.87 2.33.66.07-.52.28-.87.5-1.07-1.78-.2-3.65-.89-3.65-3.95 0-.87.31-1.59.82-2.15-.08-.2-.36-1.02.08-2.12 0 0 .67-.21 2.2.82a7.6 7.6 0 0 1 4 0c1.53-1.04 2.2-.82 2.2-.82.44 1.1.16 1.92.08 2.12.51.56.82 1.27.82 2.15 0 3.07-1.87 3.75-3.65 3.95.29.25.54.73.54 1.48v2.2c0 .21.15.46.55.38A8 8 0 0 0 16 8c0-4.42-3.58-8-8-8Z" /></svg>;

export default function Footer({ theme, setTheme, setFilters }: Props) {
  const platform = (id: string) => () => { setFilters({ ...EMPTY, platform: id }); location.hash = 'solutions'; };
  const cols: { title: string; links: { label: string; href: string; onClick?: () => void; soon?: boolean }[] }[] = [
    { title: 'Product', links: [
      { label: 'Browse solutions', href: '#solutions' },
      { label: 'Downloads', href: '#downloads' },
      { label: 'AI assistant', href: '#downloads' },
      { label: 'Pricing', href: '#pricing' },
      { label: 'Submit a problem', href: '#submit' },
    ] },
    { title: 'Platforms', links: PLATFORMS.map(p => ({ label: p.name, href: '#solutions', onClick: platform(p.id), soon: p.soon })) },
    { title: 'Resources', links: [
      { label: 'Contributing', href: REPO },
      { label: 'JSON API', href: `${REPO}/blob/main/docs/API.md` },
      { label: 'Roadmap', href: `${REPO}/issues` },
      { label: 'Launch and growth plan', href: `${REPO}/blob/main/docs/LAUNCH_AND_GROWTH.md` },
      { label: 'Report a wrong answer', href: `${REPO}/issues` },
    ] },
    { title: 'Project', links: [
      { label: 'From the creator', href: '#creator' },
      { label: 'Contact', href: '#contact' },
      { label: 'GitHub', href: REPO },
      { label: 'MIT license', href: `${REPO}/blob/main/LICENSE` },
    ] },
  ];
  return (
    <footer className="site-footer">
      <div className="wrap">
        <section className="foot-story" aria-label="The study-ops story" {...tilt}>
          <div>
          <div className="journey" aria-hidden="true">
            <span className="stop">3 scattered repos</span><i />
            <span className="stop hub">one open hub</span><i />
            <span className="stop">your own GitHub</span>
          </div>
          <h2><CountUp id="foot-story" value={TOTAL} /> solutions, gathered in one place. Now they're yours too.</h2>
          <p>Solve it once, keep it forever. Every solution here is open and free to browse, and every solution or explanation you add helps the next person preparing for an interview.</p>
          <ul className="foot-facts">
            <li><b><CountUp id="foot-platforms" value={PLATFORMS.length} /></b> platforms</li>
            <li><b><CountUp id="foot-total" value={TOTAL} /></b> solutions to start</li>
            <li><b><CountUp id="foot-langs" value={Object.keys(LANGS).length} /></b> languages</li>
            <li><b>MIT</b> open source</li>
          </ul>
          <div className="cta-row">
            <a className="btn primary" href={REPO}>Star on GitHub</a>
            <a className="btn ghost" href="#submit">Submit a problem</a>
          </div>
          </div>
          <CodeCards />
        </section>
        <div className="foot-top">
          <div className="foot-brand">
            <a className="logo" href="#" aria-label="study-ops home"><Logo /><span>study-ops</span></a>
            <p>Open-source solutions for LeetCode, GeeksforGeeks, HackerRank, Codeforces and CodeChef. Find it, learn it, keep it.</p>
            <div className="foot-social">
              <a className="icon-btn" href={REPO} aria-label="study-ops on GitHub" title="study-ops on GitHub">{GH}</a>
            </div>
          </div>
          <nav className="foot-cols" aria-label="Footer">
            {cols.map(c => (
              <div key={c.title}>
                <h3>{c.title}</h3>
                <ul>{c.links.map(l => (
                  <li key={l.label}><a href={l.href} onClick={l.onClick}>{l.label}</a>{l.soon && <span className="soon-tag">Soon</span>}</li>
                ))}</ul>
              </div>
            ))}
          </nav>
        </div>
        <div className="foot-bottom">
          <span>© {new Date().getFullYear()} study-ops · Open source under the MIT license</span>
          <div className="foot-actions">
            <ThemeToggle theme={theme} setTheme={setTheme} />
            <button type="button" className="btn ghost foot-top-btn" aria-label="Back to top" onClick={toTop}>Back to top <span aria-hidden="true">↑</span></button>
          </div>
        </div>
        {SHOW_POLICIES && <nav className="foot-policies" aria-label="Policies"><a href="#terms">Terms of Service</a><a href="#privacy">Privacy Policy</a><a href="#refunds">Refunds and cancellation</a></nav>}
        <p className="foot-legal">Platform names and logos are trademarks of their respective owners. study-ops is not affiliated with or endorsed by them.</p>
      </div>
    </footer>
  );
}
