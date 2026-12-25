import { useEffect, useState } from 'react';
import { PLATFORMS, TAB_LABELS } from '../data/site';
import type { Lang, PlatformId } from '../data/types';
import { clearPrefill, getPrefill, submitProblem } from '../lib/submit';
import { to } from '../lib/url';

const LIVE = PLATFORMS;
const LANG_KEYS = Object.keys(TAB_LABELS) as Lang[];

export default function Submit() {
  const [pre] = useState(getPrefill);
  useEffect(clearPrefill, []);
  const [v, setV] = useState({
    title: pre?.title ?? '', platform: (pre && pre.platform !== 'all' ? pre.platform : 'leetcode') as PlatformId,
    url: '', number: '', difficulty: '', summary: '', withSolution: false, lang: 'py' as Lang, code: '', name: '',
  });
  const [errors, setErrors] = useState<string[]>([]);
  const [done, setDone] = useState(false);
  const ch = (k: keyof typeof v) => (e: React.ChangeEvent<HTMLInputElement | HTMLTextAreaElement | HTMLSelectElement>) =>
    setV({ ...v, [k]: e.target.type === 'checkbox' ? (e.target as HTMLInputElement).checked : e.target.value });

  const submit = async (e: React.FormEvent) => {
    e.preventDefault();
    const errs: string[] = [];
    if (!v.title.trim()) errs.push('Add the problem title.');
    if (!/^https:\/\/\S+\.\S+/.test(v.url.trim())) errs.push('Add the link to the problem on its platform (starting with https://).');
    if (v.summary.trim().length < 20) errs.push('Describe the problem in a sentence or two, in your own words.');
    if (v.withSolution && !v.code.trim()) errs.push('Paste your solution, or untick “I have a solution”.');
    setErrors(errs);
    if (errs.length) return;
    // Captcha placeholder: the token will come from the captcha widget once it is added.
    await submitProblem({
      title: v.title.trim(), platform: v.platform, url: v.url.trim(), number: v.number.trim() || undefined,
      difficulty: (v.difficulty || undefined) as 'Easy' | 'Medium' | 'Hard' | undefined, summary: v.summary.trim(),
      solution: v.withSolution ? { lang: v.lang, code: v.code } : undefined, name: v.name.trim() || undefined,
    }, null);
    setDone(true);
    window.scrollTo(0, 0);
  };

  if (done) return (
    <main>
      <section className="page-head band"><div className="wrap">
        <h1>Thanks for the problem.</h1>
        <p className="lead">Here is what happens to a submission once this goes live.</p>
      </div></section>
      <section className="band"><div className="wrap">
        <ol className="steps">
          <li><b>A pull request opens</b><span>A bot adds “{v.title.trim()}” to the study-ops repository as a pull request.</span></li>
          <li><b>It gets reviewed</b><span>A maintainer checks the summary and {v.withSolution ? 'your solution' : 'the details'}.</span></li>
          <li><b>It goes live</b><span>{v.withSolution ? 'Once merged, your solution appears on the site.' : 'Once merged, it is listed as Wanted so someone can solve it.'}</span></li>
        </ol>
        <p className="notice">This is a preview: submissions are not connected yet, so nothing was sent.</p>
        <div className="cta-row"><a className="btn primary" href={to('#solutions')}>Back to solutions</a>
          <button type="button" className="btn ghost" onClick={() => { setDone(false); setV({ ...v, title: '', url: '', number: '', summary: '', code: '' }); }}>Submit another</button></div>
      </div></section>
    </main>
  );

  return (
    <main>
      <section className="page-head band"><div className="wrap">
        <h1>Submit your problem</h1>
        <p className="lead">Can't find a problem? Tell us about it. Each submission becomes a pull request that is reviewed before it goes on the site. A solution is optional: without one, the problem is listed as Wanted so others can solve it.</p>
      </div></section>
      <section className="band"><div className="wrap split">
        <form className="panel form" onSubmit={submit} noValidate>
          <label htmlFor="s-title">Problem title</label>
          <input id="s-title" value={v.title} onChange={ch('title')} placeholder="For example, Merge k Sorted Lists" />
          <div className="two">
            <div><label htmlFor="s-platform">Platform</label>
              <select id="s-platform" value={v.platform} onChange={ch('platform')}>{LIVE.map(p => <option key={p.id} value={p.id}>{p.name}</option>)}</select></div>
            <div><label htmlFor="s-diff">Difficulty</label>
              <select id="s-diff" value={v.difficulty} onChange={ch('difficulty')}><option value="">Not sure</option><option>Easy</option><option>Medium</option><option>Hard</option></select></div>
          </div>
          <div className="two">
            <div><label htmlFor="s-url">Link to the problem</label><input id="s-url" type="url" inputMode="url" value={v.url} onChange={ch('url')} placeholder="https://" /></div>
            <div><label htmlFor="s-num">Problem number <span className="opt-l">(optional)</span></label><input id="s-num" value={v.number} onChange={ch('number')} /></div>
          </div>
          <label htmlFor="s-summary">Short description, in your own words</label>
          <textarea id="s-summary" rows={4} value={v.summary} onChange={ch('summary')} />
          <p className="hint">Please don't paste the full problem statement: it belongs to the platform. We link to it instead.</p>

          <label className="check"><input id="s-has" type="checkbox" checked={v.withSolution} onChange={ch('withSolution')} /> I have a solution to share</label>
          {v.withSolution && <>
            <label htmlFor="s-lang">Language</label>
            <select id="s-lang" value={v.lang} onChange={ch('lang')}>{LANG_KEYS.map(l => <option key={l} value={l}>{TAB_LABELS[l]}</option>)}</select>
            <label htmlFor="s-code">Solution</label>
            <textarea id="s-code" className="mono" rows={10} value={v.code} onChange={ch('code')} spellCheck={false} />
          </>}

          <label htmlFor="s-name">Your name or GitHub username <span className="opt-l">(optional, for credit)</span></label>
          <input id="s-name" value={v.name} onChange={ch('name')} autoComplete="nickname" />

          {/* Captcha placeholder: replace with the captcha widget before submissions go live. */}
          <div className="captcha" aria-label="Spam check placeholder">Spam check goes here</div>

          {errors.length > 0 && <ul className="errors" role="alert">{errors.map(e => <li key={e}>{e}</li>)}</ul>}
          <button type="submit" className="btn primary">Submit problem</button>
        </form>
        <div className="aside">
          <h2>What happens next</h2>
          <ol className="steps compact">
            <li><b>A pull request opens</b><span>A bot turns your submission into a pull request on GitHub, so you don't need an account.</span></li>
            <li><b>It gets reviewed</b><span>A maintainer checks it, tidies the write-up and merges it.</span></li>
            <li><b>It shows up here</b><span>With a solution it's ready to study. Without one, it's listed as Wanted.</span></li>
          </ol>
        </div>
      </div></section>
    </main>
  );
}
