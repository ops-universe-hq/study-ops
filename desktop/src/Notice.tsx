import { useEffect } from 'react';
import { shortcut } from './platform';

export interface Message { text: string; undo?: () => void }

export default function Notice({ message, onDone }: { message: Message | null; onDone: () => void }) {
  useEffect(() => {
    if (!message?.undo) return; // errors stay until dismissed
    const t = setTimeout(onDone, 8000);
    return () => clearTimeout(t);
  }, [message]);
  return (
    <div role="status">
      {message && (
        <div className="notice">
          <span>{message.text}</span>
          <button type="button" onClick={() => { message.undo?.(); onDone(); }}>{message.undo ? <>Undo <kbd>{shortcut('Z')}</kbd></> : 'Dismiss'}</button>
        </div>
      )}
    </div>
  );
}
