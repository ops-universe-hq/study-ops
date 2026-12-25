import { useEffect, useState, type FormEvent } from 'react';
import Dialog from './Dialog';
import { connect, disconnect, removeLicence, type Provider } from './native';
import { niceDate } from './Unlock';
import type { AssistantState } from './useAssistant';

function Row({ provider: p, ai }: { provider: Provider; ai: AssistantState }) {
  const [editing, setEditing] = useState(false);
  const [key, setKey] = useState('');
  const [url, setUrl] = useState('');
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const server = p.id === 'server';
  const needsKey = p.group === 'key' || server;
  const close = () => { setEditing(false); setKey(''); setUrl(''); setError(null); };

  const work = async (run: () => Promise<void>) => {
    setBusy(true); setError(null);
    try { await run(); await ai.refresh(); close(); } catch (e) { setError(String(e)); }
    setBusy(false);
  };
  const save = (e: FormEvent) => {
    e.preventDefault();
    work(async () => { await connect(p.id, key, server ? url : null); ai.chooseProvider(p.id); ai.retryModels(); });
  };
  const status = p.ready ? (needsKey ? 'Connected' : 'Ready') : p.group === 'tool' ? 'Not installed' : needsKey ? '' : 'Not running';

  return (
    <li className="connection">
      <div className="connection-row">
        <span className="connection-name">{p.name}</span>
        {status && <small className={p.ready ? 'on' : ''}>{status}</small>}
        {!needsKey && !p.ready && <a href={p.get}>Get it</a>}
        {needsKey && (p.ready
          ? <button type="button" className="head-btn" disabled={busy} onClick={() => work(() => disconnect(p.id))}>Remove</button>
          : !editing && <button type="button" className="head-btn" onClick={() => setEditing(true)}>{server ? 'Add address' : 'Add key'}</button>)}
      </div>
      {editing && (
        <form className="connection-form" onSubmit={save}>
          {server && <label>Address<input type="url" autoFocus required placeholder="http://localhost:8080/v1" value={url} onChange={e => setUrl(e.target.value)} /></label>}
          <label>{server ? 'Key, if it needs one' : `${p.name} API key`}
            <input type="password" autoFocus={!server} required={!server} autoComplete="off" spellCheck={false} value={key} onChange={e => setKey(e.target.value)} />
          </label>
          {!server && <a href={p.get}>Get a key</a>}
          <span className="connection-end">
            <button type="button" className="text-btn" disabled={busy} onClick={close}>Cancel</button>
            <button type="submit" className="send" disabled={busy}>{busy ? 'Checking…' : 'Connect'}</button>
          </span>
        </form>
      )}
      {(error ?? p.problem) && <p className="answer-note bad" role="alert">{error ?? p.problem}</p>}
    </li>
  );
}

function LicenceRow({ ai }: { ai: AssistantState }) {
  const [error, setError] = useState<string | null>(null);
  const l = ai.licence;
  if (!l || l.state === 'none') return null;
  return (
    <section>
      <h3>Your licence</h3>
      <p>Keep your copy of the key. You need it to unlock the assistant again after removing it.</p>
      <div className="connection-row">
        <span className="connection-name">Licence {l.number}</span>
        <small className={l.state === 'active' ? 'on' : ''}>{l.state === 'active' ? 'Works until' : 'Ended on'} {niceDate(l.until)}</small>
        <button type="button" className="head-btn" onClick={() => removeLicence().then(ai.refreshLicence, e => setError(String(e)))}>Remove</button>
      </div>
      {error && <p className="answer-note bad" role="alert">{error}</p>}
    </section>
  );
}

const SECTIONS: { group: Provider['group']; title: string; text: string }[] = [
  { group: 'tool', title: 'Installed on this computer', text: 'These use the account you are already signed in to, and count towards its limits.' },
  { group: 'local', title: 'Local models', text: 'Free and private: with Ollama or LM Studio, nothing leaves this computer.' },
  { group: 'key', title: 'Your API keys', text: 'The provider bills you directly. Keys are kept in your system’s password store and are sent only to that provider.' },
];

export default function Connections({ open, onClose, ai }: { open: boolean; onClose: () => void; ai: AssistantState }) {
  useEffect(() => { if (open) ai.refresh(); }, [open]);
  return (
    <Dialog open={open} onClose={onClose} label="AI connections" className="sheet connections">
      {/* Closed, it holds nothing: a half-typed key is not kept around. */}
      {open && <>
        <h2>AI connections</h2>
        <div className="connections-list">
          {!ai.providers && <p role="status">Looking for AI on this computer…</p>}
          {ai.providers && SECTIONS.map(s => (
            <section key={s.group}>
              <h3>{s.title}</h3>
              <p>{s.text}</p>
              <ul>{ai.providers!.filter(p => p.group === s.group).map(p => <Row key={p.id} provider={p} ai={ai} />)}</ul>
            </section>
          ))}
          <LicenceRow ai={ai} />
        </div>
        <div className="sheet-end">
          <button type="button" className="btn ghost" onClick={() => ai.refresh()}>Check again</button>
          <button type="button" className="btn ghost" onClick={onClose}>Done</button>
        </div>
      </>}
    </Dialog>
  );
}
