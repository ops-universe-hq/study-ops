import type { RefObject } from 'react';
import CodeTabs from '@site/components/CodeTabs';
import PlatformIcon from '@site/components/PlatformIcon';
import { FEATURE } from '@site/data/problems';
import { REPO, platformName } from '@site/data/site';
import type { Lang, Problem, Solution } from '@site/data/types';
import { related } from '@site/lib/filters';
import { useSolution } from '@site/lib/solution';
import Assistant from './Assistant';
import Icon from './Icon';
import type { AssistantState } from './useAssistant';
import { windowSteps } from './walkthrough';

export const hasSolution = (p: Problem | undefined) => !!p && !p.wanted;

const source = (p: Problem) => `${REPO}/tree/main/solutions/${p.platform === 'gfg' ? 'geeksforgeeks' : p.platform}/${p.folder}`;

// The walkthrough's own code first in each language, then the library's. Same as the website's ProblemPage, which does not export it.
const featured = (library: Solution[] = []): Solution[] => (Object.keys(FEATURE.code) as Lang[]).flatMap(lang =>
  [{ lang, code: FEATURE.code[lang]! }, ...library.filter(s => s.lang === lang && lang !== 'cpp')]);

function LibrarySolution({ problem: p, file, failed, retry }: { problem: Problem } & ReturnType<typeof useSolution>) {
  const facts = [['Time', p.time], ['Space', file?.space], ['Pattern', p.pattern]].filter(([, value]) => value);
  return (
    <div className={file?.approach ? 'solution' : 'solution-only'}>
      {(file?.approach || facts.length > 0) && (
        <div className="explain">
          {file?.approach && <><h2>Approach</h2>{file.approach.split(/\n{2,}/).map((t, i) => <p key={i}>{t}</p>)}</>}
          {facts.length > 0 && <dl className="cost">{facts.map(([name, value]) => <div key={name}><dt>{name}</dt><dd>{value}</dd></div>)}</dl>}
        </div>
      )}
      <div className="solution-code">
        <h2>Solution</h2>
        {p.wanted ? <p>Not solved yet. <a href={source(p)}>Add a solution on GitHub</a>.</p>
          : file ? <CodeTabs solutions={file.solutions} />
          : failed ? <p role="alert">The code didn't load. <button type="button" className="head-btn" onClick={retry}>Try again</button></p>
          : <div className="code code-wait" role="status"><span className="sr">Loading the solution</span></div>}
        {file && <p className="write-up">{!file.approach && 'Nobody has written up the approach yet. '}<a href={source(p)}>{file.approach ? 'View or improve this solution on GitHub' : 'Add one on GitHub'}</a></p>}
      </div>
    </div>
  );
}

function Walkthrough() {
  return (
    <ol className="window">
      {windowSteps(FEATURE.example).map((step, i) => (
        <li key={i}>
          <span className="cells">
            {[...FEATURE.example].map((c, j) => <span key={j} className={j >= step.left && j <= step.right ? 'in' : ''} data-new={j === step.right}>{c}</span>)}
          </span>
          <span className="note">Window “{FEATURE.example.slice(step.left, step.right + 1)}”, best so far {step.best}</span>
        </li>
      ))}
    </ol>
  );
}

interface Props {
  problem: Problem | undefined;
  /** Fade the content in. Off for keyboard moves, which should feel instant. */
  animate: boolean;
  saved: boolean;
  onSave: () => void;
  onPick: (p: Problem) => void;
  onBack: () => void;
  readerRef: RefObject<HTMLElement>;
  assistant: boolean;
  onAssistant: () => void;
  onConnect: () => void;
  ai: AssistantState;
  askRef: RefObject<HTMLTextAreaElement>;
}

export default function Reader({ problem: p, animate, saved, onSave, onPick, onBack, readerRef, assistant, onAssistant, onConnect, ai, askRef }: Props) {
  const full = p?.id === FEATURE.id;
  const solution = useSolution(p?.id);
  return (
    <section className="reader" aria-label={assistant ? 'Assistant' : 'Solution'}>
      <div className="pane-head" data-tauri-drag-region>
        <button type="button" className="tool-btn reader-back" onClick={onBack} aria-label="Back to the list"><Icon name="back" /></button>
        {p && <span className="crumb"><PlatformIcon id={p.platform} />{platformName(p.platform)}{p.num ? ` #${p.num}` : ''}</span>}
        {p && (
          <button type="button" className="head-btn ask" onClick={onAssistant} title={assistant ? 'Back to the solution (A)' : 'Ask the assistant (A)'}>
            {!assistant && <Icon name="spark" />}{assistant ? 'Solution' : 'Ask'}
          </button>
        )}
        {p && (
          <button type="button" className="head-btn save" aria-pressed={saved} onClick={onSave} title={saved ? 'Remove from saved (S)' : 'Save this problem (S)'}>
            <Icon name="bookmark" />{saved ? 'Saved' : 'Save'}
          </button>
        )}
        {p?.url && <a className="head-btn" href={p.url} aria-label={`Open on ${platformName(p.platform)}`}><span>Open<span className="platform-name"> on {platformName(p.platform)}</span></span><Icon name="out" /></a>}
      </div>
      {assistant && p ? <Assistant problem={p} ai={ai} onConnect={onConnect} inputRef={askRef} /> : (
      /* Keyed by problem so each one starts at the top with the first language selected. */
      <main key={p?.id} ref={readerRef} className="reader-scroll" tabIndex={0} aria-label={p?.title ?? 'No problem selected'}>
        {!p ? <p className="reader-none">No problem selected.</p> : (
          <article className={'reader-body' + (animate ? ' fade' : '')}>
            <h1>{p.title}</h1>
            <p className="facts">
              {p.diff && <span className={'diff ' + p.diff.toLowerCase()}>{p.diff}</span>}
              {[p.pattern, ...p.topics].filter((t, i, all) => t && all.indexOf(t) === i).map(t => <span className="tag" key={t}>{t}</span>)}
            </p>
            {p.summary && <p className="summary">{p.summary}</p>}
            {full ? (
              <div className="solution">
                <div className="explain">
                  <h2>Approach</h2>
                  <ol className="approach">{FEATURE.approach.map(t => <li key={t}>{t}</li>)}</ol>
                  <p>{FEATURE.why}</p>
                  <dl className="cost"><div><dt>Time</dt><dd>{FEATURE.time}</dd></div><div><dt>Space</dt><dd>{FEATURE.space}</dd></div></dl>
                </div>
                <div className="solution-code"><h2>Solution</h2><CodeTabs key={solution.file ? 'all' : 'own'} solutions={featured(solution.file?.solutions)} /></div>
                <div className="walk"><h2>Walkthrough on “{FEATURE.example}”</h2><Walkthrough /></div>
              </div>
            ) : (
              <LibrarySolution problem={p} {...solution} />
            )}
            {related(p).length > 0 && <h2>Related problems</h2>}
            <ul className="related">
              {related(p).map(r => (
                <li key={r.id}><button type="button" onClick={() => onPick(r)}><span>{r.title}</span>{r.diff && <small><span className={'dot ' + r.diff.toLowerCase()} />{r.diff}</small>}</button></li>
              ))}
            </ul>
          </article>
        )}
      </main>
      )}
    </section>
  );
}
