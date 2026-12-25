import CodeTabs from '../components/CodeTabs';
import PlatformIcon from '../components/PlatformIcon';
import ProblemCard from '../components/ProblemCard';
import { FEATURE } from '../data/problems';
import { LANGS, PLATFORMS, REPO } from '../data/site';
import type { Lang, Problem, Solution } from '../data/types';
import { related } from '../lib/filters';
import { useSolution } from '../lib/solution';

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

export default function ProblemPage({ problem: p }: { problem: Problem | null }) {
  const feat = p?.id === FEATURE.id;
  const { file, failed, retry } = useSolution(p?.id);
  if (!p) return <main className="band wrap"><h1>Problem not found</h1><a href="#solutions">Back to solutions</a></main>;
  const pf = PLATFORMS.find(x => x.id === p.platform)!;
  const source = `${REPO}/tree/main/solutions/${p.platform === 'gfg' ? 'geeksforgeeks' : p.platform}/${p.folder}`;
  const rel = related(p);
  return (
    <main className="band">
      <div className="wrap">
        <p><a href="#solutions">Back to solutions</a></p>
        <p className="meta"><span className="pname"><PlatformIcon id={pf.id} />{pf.name}</span>{p.num ? ` · #${p.num}` : ''}{p.diff && <> · <span className={'diff ' + p.diff.toLowerCase()}>{p.diff}</span></>}</p>
        <h1>{p.title}</h1>
        <ul className="tags">{p.topics.map(t => <li key={t}>{t}</li>)}{p.pattern && <li className="pat">{p.pattern}</li>}</ul>
        <div className="ide">
          <div>
            <h2>The problem</h2>
            {p.summary && <p>{p.summary}</p>}
            {p.url
              ? <p><a className="out" href={p.url}>Read the full problem statement on {pf.name}</a></p>
              : <p>This one was solved before links were recorded. Look for its title on <a className="out" href={pf.home}>{pf.name}</a>.</p>}
            <p className="fine">Problem statements belong to {pf.name}, so study-ops links to them instead of copying them.</p>
            {(feat || file?.approach) && <h2>Approach{p.pattern && `: ${p.pattern.toLowerCase()}`}</h2>}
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
                <dl className="cx"><div><dt>Time</dt><dd>{FEATURE.time}</dd></div><div><dt>Space</dt><dd>{FEATURE.space}</dd></div></dl>
              </>
            ) : (
              <>
                {file?.approach?.split(/\n{2,}/).map((t, i) => <p key={i}>{t}</p>)}
                <dl className="cx">
                  {p.time && <div><dt>Time</dt><dd>{p.time}</dd></div>}
                  {file?.space && <div><dt>Space</dt><dd>{file.space}</dd></div>}
                  {p.langs.length > 0 && <div><dt>Solved in</dt><dd>{p.langs.map(l => LANGS[l]).join(', ')}</dd></div>}
                </dl>
                {file && !file.approach && <p className="fine">Nobody has written up the approach yet. <a href={source}>Add one on GitHub</a>.</p>}
              </>
            )}
          </div>
          <div>
            {feat ? (
              <>
                <h2>Solution</h2>
                <CodeTabs key={file ? 'all' : 'own'} solutions={featured(file?.solutions)} />
                <p className="fine">The C++ and the numbered versions come from the library. The other tabs were written for this walkthrough.</p>
              </>
            ) : (
              <>
                <h2>Solution</h2>
                {p.wanted ? <p>Not solved yet. <a href={source}>Add a solution on GitHub</a>.</p>
                  : file ? <CodeTabs key={p.id} solutions={file.solutions} />
                  : failed ? <p role="alert">The code didn't load. <button type="button" className="btn ghost" onClick={retry}>Try again</button> or <a href={source}>open it on GitHub</a>.</p>
                  : <div className="code code-wait" role="status"><span className="sr">Loading the solution</span></div>}
                {!p.wanted && file && <p className="fine"><a href={source}>View or improve this solution on GitHub</a></p>}
              </>
            )}
          </div>
        </div>
        {rel.length > 0 && <><h2 className="gap">Related problems</h2><div className="grid">{rel.map(r => <ProblemCard key={r.id} p={r} />)}</div></>}
      </div>
    </main>
  );
}
