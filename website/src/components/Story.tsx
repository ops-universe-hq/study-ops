import { useEffect, useRef } from 'react';
import { PLATFORMS, REPO, TOTAL } from '../data/site';
import PlatformIcon from './PlatformIcon';
import CountUp from './CountUp';
import { to } from '../lib/url';

const I = {
  search: <path d="M10.5 4a6.5 6.5 0 1 0 4.03 11.6l4.43 4.43 1.41-1.41-4.43-4.43A6.5 6.5 0 0 0 10.5 4Zm0 2a4.5 4.5 0 1 1 0 9 4.5 4.5 0 0 1 0-9Z" />,
  book: <path d="M5 4h6a3 3 0 0 1 3 3v13a2 2 0 0 0-2-2H5V4Zm14 0h-3a3 3 0 0 0-1 .17V20a2 2 0 0 1 2-2h2V4Z" />,
  branch: <path d="M7 3a3 3 0 0 0-1 5.83v6.34A3 3 0 1 0 8 15.2V13a2 2 0 0 1 2-2h4a4 4 0 0 0 4-4v-.17A3 3 0 1 0 16 6.8V7a2 2 0 0 1-2 2h-4a3.98 3.98 0 0 0-2 .54V8.83A3 3 0 0 0 7 3Z" />,
  layers: <path d="m12 3 9 5-9 5-9-5 9-5Zm-7.2 8.6L12 15.6l7.2-4 1.8 1-9 5-9-5 1.8-1Z" />,
  spark: <path d="M12 2l2.2 6.3L20 10l-5.8 1.7L12 18l-2.2-6.3L4 10l5.8-1.7L12 2Z" />,
  lost: <path d="M12 3a9 9 0 1 0 9 9h-2a7 7 0 1 1-2.05-4.95L14 10h7V3l-2.62 2.62A8.97 8.97 0 0 0 12 3Z" />,
};
const Icon = ({ d }: { d: JSX.Element }) => <span className="ichip" aria-hidden="true"><svg viewBox="0 0 24 24">{d}</svg></span>;

// Accepted solutions shown on Ankit's public profiles on 25 December 2026, rounded: LeetCode 1,718,
// GeeksforGeeks 776, HackerRank 286, Codeforces 117, Codewars 0.
const SOLVED = 2900;

// The founder note, told as chapters, from Ankit's own note and profiles.
const CHAPTERS = [
  { k: 'The practice', t: `About ${SOLVED.toLocaleString('en-US')} solutions accepted`, d: 'That\u2019s the count across my LeetCode, GeeksforGeeks, HackerRank, Codeforces and Codewars profiles. I\u2019ve built software for over 14 years.', icon: I.book },
  { k: 'The catch', t: 'Keeping track was the hard part', d: 'The solving was never the hardest part. My solutions sat in three repos, and the patterns I learned faded.', icon: I.lost },
  { k: 'The cycle', t: 'Every interview season, starting over', d: 'Each time a new round of interviews came up, it felt like learning everything again from scratch.', icon: I.layers },
  { k: 'The fix', t: 'The place I wish I\u2019d had', d: 'One hub for every platform, where you find a problem in seconds, understand the idea behind it, and see it solved in the language you think in.', icon: I.spark },
  { k: 'For you', t: 'Practice that turns into proof', d: 'For developers sharpening up for their next role, and graduates walking into their first technical interview. Your progress stays synced to your own GitHub.', icon: I.branch },
];

const STEPS = [
  { t: 'Pick a platform', d: 'Start from where you practise: LeetCode, GeeksforGeeks, HackerRank, Codeforces or CodeChef.', icon: I.search },
  { t: 'Learn the solution', d: 'Read the approach, walk through an example, check the complexity and compare the code in four languages.', icon: I.book },
  { t: 'Sync to GitHub', d: 'The browser extension commits every accepted submission to your own repository, so your progress stays yours.', icon: I.branch },
];
// What one solved problem leaves behind, and where each piece ends up.
const PIECES = [
  { t: 'The solution', d: 'on one site', icon: I.search },
  { t: 'The idea behind it', d: 'on a blog', icon: I.book },
  { t: 'The code', d: 'in a gist', icon: I.branch },
  { t: 'Your progress', d: 'behind five logins', icon: I.layers },
];
const PAINS = [
  { t: 'Five sites, five logins', d: 'Your history is split across platforms that don\u2019t talk to each other.', icon: I.layers },
  { t: 'Explanations elsewhere', d: 'The solution is on one site, the idea behind it on a blog, the code in a gist.', icon: I.search },
  { t: 'Patterns fade', d: 'Come back to sliding window after a month and it feels new again.', icon: I.lost },
];

// Fades sections in as they scroll into view. Without IntersectionObserver, or with reduced
// motion, everything simply shows.
function useReveal() {
  const ref = useRef<HTMLElement>(null);
  useEffect(() => {
    const root = ref.current;
    if (!root || !('IntersectionObserver' in window) || matchMedia('(prefers-reduced-motion: reduce)').matches) return;
    root.classList.add('reveal-on');
    const io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { e.target.classList.add('shown'); io.unobserve(e.target); } }), { threshold: 0.12 });
    root.querySelectorAll('.reveal').forEach(el => io.observe(el));
    return () => io.disconnect();
  }, []);
  return ref;
}

// The home page story: the problem, the idea, how it works, proof, a note from the creator, a call to action.
export default function Story() {
  const ref = useReveal();
  const max = Math.max(...PLATFORMS.map(p => p.count));
  return (
    <section className="story" aria-label="Why study-ops" ref={ref}>
      <div className="wrap">
        <div className="beat-head reveal">
          <p className="beat-k">The problem</p>
          <h2>Your practice is scattered across five sites.</h2>
        </div>
        <div className="bento">
          {/* No scroll reveal here: this card carries the section's point, so it is never hidden. */}
          <article className="bcard wide scatter-card">
            <p className="lead">Solutions live on one site, explanations on another, and the progress you made last month sits behind five different logins.</p>
            <ul className="pieces">
              {PIECES.map(x => <li key={x.t}><Icon d={x.icon} /><span><b>{x.t}</b> {x.d}</span></li>)}
            </ul>
            <div className="scatter" aria-hidden="true">
              {PLATFORMS.map((p, i) => <span key={p.id} style={{ '--i': i } as React.CSSProperties}><PlatformIcon id={p.id} />{p.name}</span>)}
            </div>
          </article>
          {PAINS.map((x, i) => (
            <article className="bcard reveal" key={x.t} style={{ '--d': i + 1 } as React.CSSProperties}>
              <Icon d={x.icon} /><h3>{x.t}</h3><p>{x.d}</p>
            </article>
          ))}
        </div>

        <div className="turn reveal">
          <Icon d={I.spark} />
          <div>
            <p className="beat-k">The idea</p>
            <h2>One place to find it, learn it and keep it.</h2>
            <p>study-ops brings worked solutions for every platform into one open library, and keeps a copy of what you solve in your own GitHub repository.</p>
          </div>
        </div>

        <div className="beat-head reveal"><p className="beat-k">How it works</p><h2>Three steps, every day.</h2></div>
        <ol className="bento steps-bento">
          {STEPS.map((s, i) => (
            <li className="bcard reveal" key={s.t} style={{ '--d': i } as React.CSSProperties}>
              <div className="bhead"><Icon d={s.icon} /><span className="num">{i + 1}</span></div>
              <h3>{s.t}</h3><p>{s.d}</p>
            </li>
          ))}
        </ol>

        <div className="bento proof">
          <article className="bcard tall reveal">
            <p className="beat-k">Where it starts</p>
            <p className="big"><CountUp id="proof-total" value={TOTAL} /></p>
            <p>solutions on day one, across LeetCode, GeeksforGeeks and HackerRank. Codeforces and CodeChef follow.</p>
          </article>
          <article className="bcard wide reveal" style={{ '--d': 1 } as React.CSSProperties}>
            <div className="bars">
              {PLATFORMS.map(p => (
                <div key={p.id}>
                  <span>{p.name}</span>
                  <i style={{ '--w': `${Math.max(2, (p.count / max) * 100)}%`, opacity: p.count ? 1 : 0.35 } as React.CSSProperties} />
                  <span>{p.count ? <CountUp id={`bar-${p.id}`} value={p.count} /> : 'Soon'}</span>
                </div>
              ))}
            </div>
          </article>
        </div>

        <section className="founder" id="creator" aria-labelledby="founder-h">
          <div className="founder-head reveal">
            <p className="beat-k">From the creator</p>
            <h2 id="founder-h">Why I built study-ops</h2>
            <ul className="facts" aria-label="At a glance">
              <li><b><CountUp id="fact-years" value={14} suffix="+" /></b><span>years building software</span></li>
              <li><b><CountUp id="fact-solved" value={SOLVED} prefix="~" /></b><span>solutions accepted</span></li>
              <li><b><CountUp id="fact-repos" value={3} /></b><span>repos of solutions</span></li>
            </ul>
          </div>
          <ol className="timeline">
            {CHAPTERS.map((c, i) => (
              <li className="chapter reveal" key={c.t} style={{ '--d': i } as React.CSSProperties}>
                <span className="node"><Icon d={c.icon} /></span>
                <div className="chapter-body"><p className="chapter-k">{c.k}</p><h3>{c.t}</h3><p>{c.d}</p></div>
              </li>
            ))}
          </ol>
          <figure className="pull reveal">
            <blockquote>Problem solving isn't a talent you're born with. It's a habit you build, one pattern at a time.</blockquote>
            <p>It's open source, because the best way to learn is together.</p>
            <figcaption><span className="sig">Ankit Parekh</span><span>creator of study-ops</span></figcaption>
            <div className="cta-row">
              <a className="btn primary" href={REPO}>Star on GitHub</a>
              <a className="btn ghost" href={to('#solutions')}>Browse solutions</a>
            </div>
          </figure>
        </section>

        <div className="cta reveal">
          <h2>Start with the problem you're stuck on.</h2>
          <div className="cta-row">
            <a className="btn primary" href={to('#solutions')}>Browse solutions</a>
            <a className="btn ghost" href={to('downloads/')}>Get the extensions</a>
          </div>
        </div>
      </div>
    </section>
  );
}
