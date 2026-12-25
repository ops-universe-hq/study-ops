import { useState, type FormEvent, type RefObject } from 'react';
import { LIVE } from '@site/lib/url';
import { addLicence } from './native';
import type { AssistantState } from './useAssistant';

/** `date` is a calendar day such as 2027-12-31, the same day wherever it is read. */
export const niceDate = (date: string) =>
  new Date(`${date}T00:00:00Z`).toLocaleDateString(undefined, { dateStyle: 'long', timeZone: 'UTC' });

export default function Unlock({ ai, inputRef }: { ai: AssistantState; inputRef: RefObject<HTMLTextAreaElement> }) {
  const [key, setKey] = useState('');
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const l = ai.licence;

  const unlock = async (e?: FormEvent) => {
    e?.preventDefault();
    if (!key.trim() || busy) return;
    setBusy(true); setError(null);
    try { ai.setLicence(await addLicence(key)); } catch (problem) { setError(String(problem)); setBusy(false); }
  };

  if (!l) {
    return ai.licenceError
      ? <div className="reader-scroll"><div className="ask-empty"><p className="answer-note bad" role="alert">{ai.licenceError}</p><button type="button" className="head-btn" onClick={ai.refreshLicence}>Try again</button></div></div>
      : <p className="reader-none" role="status">Checking your licence…</p>;
  }
  return (
    <div className="reader-scroll"><div className="ask-empty">
      <h1>{l.state === 'ended' ? 'Your licence has ended' : 'Unlock the assistant'}</h1>
      <p>{l.state === 'ended' && `It worked until ${niceDate(l.until)}. `}The assistant is a paid add-on. It explains problems and shows worked solutions, using an AI you choose. The library stays free.</p>
      <form className="unlock" onSubmit={unlock}>
        <label htmlFor="licence-key">Licence key</label>
        <textarea id="licence-key" ref={inputRef} rows={3} value={key} spellCheck={false} autoComplete="off" autoCapitalize="off" placeholder="SO1-…"
          aria-invalid={!!error} aria-describedby={error ? 'licence-error' : undefined} onChange={e => { setKey(e.target.value); setError(null); }}
          onKeyDown={e => { if (e.key === 'Enter' && !e.nativeEvent.isComposing) { e.preventDefault(); unlock(); } }} />
        {error && <p id="licence-error" className="answer-note bad" role="alert">{error}</p>}
        <p className="ask-actions">
          <button type="submit" className="btn primary" disabled={!key.trim() || busy}>{busy ? 'Checking…' : 'Unlock'}</button>
          <a className="btn ghost" href={`${LIVE}pricing/`}>See plans</a>
        </p>
        <p className="answer-note">No account needed. The key is checked on this computer and kept in its password store.</p>
      </form>
    </div></div>
  );
}
