import { useEffect } from 'react';
import { shortcut } from './platform';

export interface Message { text: string; undo?: () => void; acts?: { label: string; run: () => void }[]; brief?: boolean }

export default function Notice({ message, onDone }: { message: Message | null; onDone: () => void }) {
  useEffect(() => {
    if (!message?.undo && !message?.brief) return; // the rest stay until dismissed
    const t = setTimeout(onDone, 8000);
    return () => clearTimeout(t);
  }, [message]);
  return (
    <div role="status">
      {message && (
        <div className="notice">
          <span>{message.text}</span>
          {message.acts?.map(a => <button key={a.label} type="button" onClick={a.run}>{a.label}</button>)}
          <button type="button" onClick={() => { message.undo?.(); onDone(); }}>{message.undo ? <>Undo <kbd>{shortcut('Z')}</kbd></> : message.acts ? 'Later' : 'Dismiss'}</button>
        </div>
      )}
    </div>
  );
}
