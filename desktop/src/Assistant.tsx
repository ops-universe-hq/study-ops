import { useEffect, useLayoutEffect, useRef, useState, type RefObject } from 'react';
import type { Problem } from '@site/data/types';
import Answer from './Answer';
import Unlock from './Unlock';
import { openInClaude, type Provider } from './native';
import { describeProblem, type AssistantState, type Exchange } from './useAssistant';

const STARTERS = [
  ['Give me a hint', 'Give me one hint to get started, without the solution.'],
  ['Explain the approach', 'Explain the approach step by step, without the full code.'],
  ['Show a worked solution', 'Show me a full worked solution.'],
];
const GROUPS: [Provider['group'], string][] = [['tool', 'Installed on this computer'], ['local', 'Local models'], ['key', 'Your API keys']];

function Entry({ entry: e, onRetry }: { entry: Exchange; onRetry: () => void }) {
  return (
    <article className="exchange" aria-busy={e.state === 'writing'}>
      <p className="question"><span className="sr">You asked: </span>{e.question}</p>
      <p className="by">{e.by}{e.state === 'writing' && <span className="working">{e.answer ? 'Writing' : 'Thinking'}</span>}</p>
      {e.answer && <Answer text={e.answer} />}
      {e.note && <p className={'answer-note' + (e.state === 'failed' ? ' bad' : '')}>{e.note}</p>}
      {e.state === 'failed' && <button type="button" className="head-btn" onClick={onRetry}>Try again</button>}
    </article>
  );
}

interface Props {
  problem: Problem;
  ai: AssistantState;
  onConnect: () => void;
  inputRef: RefObject<HTMLTextAreaElement>;
}

export default function Assistant({ problem: p, ai, onConnect, inputRef }: Props) {
  const [draft, setDraft] = useState('');
  const [failed, setFailed] = useState<string | null>(null);
  const scroll = useRef<HTMLDivElement>(null);
  const following = useRef(true); // keep the newest text in view until the student scrolls up
  const chat = ai.chat(p);
  const last = chat[chat.length - 1];
  const writing = last?.state === 'writing';

  useEffect(() => { setDraft(''); setFailed(null); following.current = true; }, [p.id]);
  useLayoutEffect(() => {
    const el = scroll.current;
    if (el && following.current) el.scrollTop = el.scrollHeight;
  }, [last?.answer, last?.state, chat.length]);
  useLayoutEffect(() => {
    const el = inputRef.current;
    if (!el) return;
    el.style.height = 'auto';
    el.style.height = `${Math.min(el.scrollHeight + 2, 160)}px`;
  }, [draft, ai.provider?.id, ai.licence?.state]);

  const send = (question: string, retry?: string) => {
    if (!question.trim() || writing || !ai.canAsk) return;
    following.current = true;
    ai.send(p, question.trim(), retry);
    if (!retry) setDraft('');
    inputRef.current?.focus();
  };
  // The button pressed is about to go. Without this, what is typed next would run as shortcuts.
  const keepTyping = (act: () => void) => () => { act(); inputRef.current?.focus(); };
  const handOver = () => {
    setFailed(null);
    openInClaude(describeProblem(p), draft.trim() || STARTERS[1][1]).catch(e => setFailed(String(e)));
  };

  if (!ai.licence || ai.licence.state !== 'active') return <Unlock ai={ai} inputRef={inputRef} />;
  if (!ai.providers) return <p className="reader-none" role="status">Looking for AI on this computer…</p>;
  if (!ai.provider) {
    return (
      <div className="reader-scroll"><div className="ask-empty">
        <h1>Connect an AI</h1>
        <p>Use one that is already on this computer, a model that runs locally, or your own API key.</p>
        <p className="ask-actions">
          <button type="button" className="btn primary" onClick={onConnect}>Connect an AI</button>
          {ai.hasClaudeApp && <button type="button" className="btn ghost" onClick={handOver}>Ask in the Claude app</button>}
        </p>
        {failed && <p className="answer-note bad">{failed}</p>}
      </div></div>
    );
  }

  const local = ai.provider.group === 'local' && ai.provider.id !== 'server';
  return (
    <>
      <div className="reader-scroll" ref={scroll} tabIndex={0} role="log" aria-label={`Conversation about ${p.title}`}
        onScroll={e => { const el = e.currentTarget; following.current = el.scrollHeight - el.scrollTop - el.clientHeight < 40; }}>
        {chat.length ? (
          <div className="conversation">
            <h1>{p.title}</h1>
            {chat.map(e => <Entry key={e.id} entry={e} onRetry={() => send(e.question, e.id)} />)}
          </div>
        ) : (
          <div className="ask-empty">
            <h1>{p.title}</h1>
            <p>{p.summary}</p>
            <div className="starters">
              {STARTERS.map(([label, question]) => <button key={label} type="button" disabled={!ai.canAsk} onClick={() => send(question)}>{label}</button>)}
            </div>
          </div>
        )}
      </div>
      <div className="composer">
        {(ai.modelError || failed) && (
          <p className="answer-note bad" role="alert">{failed ?? ai.modelError}{!failed && <> <button type="button" className="text-btn" onClick={ai.retryModels}>Try again</button></>}</p>
        )}
        <div className="composer-box">
          <textarea ref={inputRef} rows={1} value={draft} onChange={e => setDraft(e.target.value)} aria-label={`Ask about ${p.title}`}
            placeholder={chat.length ? 'Ask a follow-up' : 'Ask about this problem'}
            onKeyDown={e => {
              if (e.key === 'Enter' && !e.shiftKey && !e.nativeEvent.isComposing) { e.preventDefault(); send(draft); }
            }} />
          <div className="composer-row">
            <select aria-label="AI to use" value={ai.provider.id} disabled={writing}
              onChange={e => (e.target.value === '+' ? onConnect() : ai.chooseProvider(e.target.value))}>
              {GROUPS.map(([group, label]) => {
                const items = ai.usable.filter(x => x.group === group);
                return items.length > 0 && <optgroup key={group} label={label}>{items.map(x => <option key={x.id} value={x.id}>{x.name}</option>)}</optgroup>;
              })}
              <option value="+">Manage AI connections…</option>
            </select>
            {ai.models.length > 0 && (
              <select aria-label="Model" value={ai.model ?? ''} disabled={writing} onChange={e => ai.chooseModel(e.target.value)}>
                {ai.models.map(m => <option key={m.id} value={m.id}>{m.name}</option>)}
              </select>
            )}
            {ai.loadingModels && <small role="status">Loading models…</small>}
            <span className="composer-end">
              {chat.length > 0 && !writing && <button type="button" className="text-btn" onClick={keepTyping(() => ai.clear(p))}>New chat</button>}
              {writing
                ? <button type="button" className="send" onClick={keepTyping(() => ai.stop(p))}>Stop</button>
                : <button type="button" className="send" disabled={!draft.trim() || !ai.canAsk} onClick={() => send(draft)}>Send</button>}
            </span>
          </div>
        </div>
        <p className="composer-note">
          {local ? `Runs on this computer with ${ai.provider.name}.` : `Your question and this problem's summary go to ${ai.provider.name}.`} Answers can be wrong, and nothing is ever submitted for you.
          {ai.hasClaudeApp && <> <button type="button" className="text-btn" onClick={handOver}>Ask in the Claude app</button></>}
        </p>
      </div>
    </>
  );
}
