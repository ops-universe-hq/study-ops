import { useEffect, useMemo } from 'react';
import CodeTabs from '../components/CodeTabs';
import PlatformIcon from '../components/PlatformIcon';
import ProblemCard from '../components/ProblemCard';
import { FEATURE } from '../data/problems';
import { PLATFORMS, REPO } from '../data/site';
import { topicPage } from '../data/topics';
import type { Lang, Problem, Solution } from '../data/types';
import { EMPTY, applyFilters, related, type Filters } from '../lib/filters';
import { go } from '../lib/navigate';
import { useSolution } from '../lib/solution';
import { platformPath, problemPath, to as link, topicPath } from '../lib/url';

// Window positions for the walkthrough example, computed rather than typed.
function steps(s: string) {
  const w = new Set<string>(); let l = 0, best = 0; const out: { l: number; r: number; best: number }[] = [];
  for (let r = 0; r < s.length; r++) {
    while (w.has(s[r])) { w.delete(s[l]); l++; }
    w.add(s[r]); best = Math.max(best, r - l + 1); out.push({ l, r, best });
  }
  return out;
}

// The walkthrough's own code first in each language, then the library's. Its C++ is the library's file.
const featured = (library: Solution[] = []): Solution[] => (Object.keys(FEATURE.code) as Lang[]).flatMap(lang =>
  [{ lang, code: FEATURE.code[lang]! }, ...library.filter(s => s.lang === lang && lang !== 'cpp')]);

const typing = (el: EventTarget | null) => el instanceof HTMLElement && (el.isContentEditable || /^(INPUT|TEXTAREA|SELECT)$/.test(el.tagName));

// The problems on either side, in the order the visitor was browsing: their filters and sorting if this
// problem is in that list, otherwise the whole library. J and K go to them.
function useNeighbours(p: Problem, filters: Filters) {
  const list = useMemo(() => {
    const mine = applyFilters(filters);
    return !mine.includes(p) ? applyFilters(EMPTY) : mine;
  }, [p, filters]);
  const at = list.indexOf(p);
  const prev = at > 0 ? list[at - 1] : undefined, next = at >= 0 ? list[at + 1] : undefined;
  useEffect(() => {
    const key = (e: KeyboardEvent) => {
      if (e.metaKey || e.ctrlKey || e.altKey || e.repeat || typing(e.target) || document.querySelector('[aria-modal="true"]')) return;
      const k = e.key.toLowerCase(), to = k === 'j' ? next : k === 'k' ? prev : undefined;
      if (to) go(link(problemPath(to)));
    };
    addEventListener('keydown', key);
    return () => removeEventListener('keydown', key);
  }, [prev, next]);
  return { prev, next };
}

const ARROW = <svg viewBox="0 0 16 16" aria-hidden="true"><path d="M10 3 5 8l5 5" /></svg>;

function Step({ to, label, k }: { to?: Problem; label: string; k: string }) {
  const body = <>{label}<kbd>{k}</kbd></>;
  return to
    ? <a className="btn ghost" href={link(problemPath(to))} title={to.title} aria-label={`${label} problem: ${to.title}`} aria-keyshortcuts={k}>{body}</a>
    : <span className="btn ghost off">{body}</span>;
}

// A link when the topic is big enough to have its own page.
const Tag = ({ name }: { name: string }) => (topicPage(name) ? <a href={link(topicPath(name))}>{name}</a> : <>{name}</>);

// Sets the O(...) part in the code font and leaves any words after it plain.
function BigO({ value }: { value?: string }) {
  if (!value) return <>not added yet</>;
  const [, o, rest] = value.match(/^(O\(.+?\))(,.*)?$/) ?? [, value];
  return <><b>{o}</b>{rest}</>;
}

function Complexity({ time, space, several, source }: { time?: string; space?: string; several: boolean; source: string }) {
  if (!time && !space) return <p className="big-o none">Time and space complexity not added yet. <a href={source}>Add it on GitHub</a></p>;
  return (
    <p className="big-o">
      <span>Time <BigO value={time} /></span>
      <span>Space <BigO value={space} /></span>
      {several && <span className="for">for the main solution</span>}
    </p>
  );
}

export default function ProblemPage({ problem: p, filters }: { problem: Problem; filters: Filters }) {
  const feat = p.id === FEATURE.id;
  const { file, failed, retry } = useSolution(p.id);
  const { prev, next } = useNeighbours(p, filters);
  const back = <a className="btn ghost back" href={link('#solutions')}>{ARROW}Back to solutions</a>;
  const pf = PLATFORMS.find(x => x.id === p.platform)!;
  const source = `${REPO}/tree/main/solutions/${p.platform === 'gfg' ? 'geeksforgeeks' : p.platform}/${p.folder}`;
  const rel = related(p);
  const solutions = feat ? featured(file?.solutions) : file?.solutions;
  const approach = feat || !!file?.approach;
  return (
    <main className="band problem-page">
      <div className="wrap">
        <nav className="prob-nav" aria-label="Problems">
          {back}
          <Step to={prev} label="Previous" k="K" />
          <Step to={next} label="Next" k="J" />
        </nav>
        <section className="prob" aria-labelledby="prob-title">
          <p className="meta"><span className="pname"><PlatformIcon id={pf.id} /><a href={link(platformPath(p.platform))}>{pf.name}</a>{p.num ? ` · #${p.num}` : ''}</span>{p.diff && <span className={'diff ' + p.diff.toLowerCase()}>{p.diff}</span>}</p>
          <h1 id="prob-title">{p.title}</h1>
          {p.summary && <p className="prob-text">{p.summary}</p>}
          {(p.topics.length > 0 || p.pattern) && <ul className="tags">{p.topics.map(t => <li key={t}><Tag name={t} /></li>)}{p.pattern && <li className="pat"><Tag name={p.pattern} /></li>}</ul>}
          <div className="prob-read">
            {p.url
              ? <a className="btn primary" href={p.url}>Read the full problem on {pf.name}</a>
              : <p>This one was solved before links were recorded. Look for its title on <a className="out" href={pf.home}>{pf.name}</a>.</p>}
            <p className="fine">Problem statements belong to {pf.name}, so study-ops links to them instead of copying them.</p>
          </div>
        </section>
        <div className={approach ? 'ide' : 'ide solo'}>
          {approach && (
            <div>
              <h2>Approach{p.pattern && `: ${p.pattern.toLowerCase()}`}</h2>
              {feat ? (
                <>
                  <ol>{FEATURE.approach.map((t, i) => <li key={i}>{t}</li>)}</ol>
                  <h3>Walkthrough on "{FEATURE.example}"</h3>
                  <ol className="window">
                    {steps(FEATURE.example).map((st, i) => (
                      <li key={i}>
                        <span className="cells">{[...FEATURE.example].map((c, j) => (
                          <span key={j} className={j >= st.l && j <= st.r ? 'in' : ''} data-new={j === st.r}>{c}</span>
                        ))}</span>
                        <span className="note">Window "{FEATURE.example.slice(st.l, st.r + 1)}", best so far {st.best}</span>
                      </li>
                    ))}
                  </ol>
                  <p>{FEATURE.why}</p>
                </>
              ) : file?.approach?.split(/\n{2,}/).map((t, i) => <p key={i}>{t}</p>)}
            </div>
          )}
          <div>
            <h2>Solution</h2>
            {p.wanted ? <p>Not solved yet. <a href={source}>Add a solution on GitHub</a>.</p>
              : solutions ? (
                <>
                  <Complexity time={feat ? FEATURE.time : p.time} space={feat ? FEATURE.space : file?.space} several={!feat && solutions.length > 1} source={source} />
                  <CodeTabs key={p.id + (file ? '' : '-own')} solutions={solutions} />
                </>
              )
              : failed ? <p role="alert">The code didn't load. <button type="button" className="btn ghost" onClick={retry}>Try again</button> or <a href={source}>open it on GitHub</a>.</p>
              : <div className="code code-wait" role="status"><span className="sr">Loading the solution</span></div>}
            {feat && <p className="fine">The C++ and the numbered versions come from the library. The other tabs were written for this walkthrough.</p>}
            {!feat && !p.wanted && file && <p className="fine">{!file.approach && 'Nobody has written up the approach yet. '}<a href={source}>View or improve this solution on GitHub</a></p>}
          </div>
        </div>
        {rel.length > 0 && <><h2 className="gap">Related problems</h2><div className="grid">{rel.map(r => <ProblemCard key={r.id} p={r} />)}</div></>}
      </div>
    </main>
  );
}
