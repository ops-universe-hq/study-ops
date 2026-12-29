import { Children, isValidElement, useEffect, useId, useState, type KeyboardEvent, type ReactElement, type ReactNode } from 'react';
import { copyText } from '../lib/hooks';

// The parts of a documentation page that plain elements can't do. Keep the words inside as children, because the search reads them there.

const NOTES = {
  tip: ['Tip', 'M8 1.5a4.5 4.5 0 0 0-2.5 8.2V11h5V9.7A4.5 4.5 0 0 0 8 1.5ZM6 13h4M6.8 15h2.4'],
  info: ['Good to know', 'M8 14.5a6.5 6.5 0 1 0 0-13 6.5 6.5 0 0 0 0 13ZM8 7.3v4M8 4.6v.1'],
  warning: ['Careful', 'M8 2 1.5 13.5h13L8 2ZM8 6.5v3.2M8 11.6v.1'],
  danger: ['Warning', 'M5.3 1.5h5.4l3.8 3.8v5.4l-3.8 3.8H5.3l-3.8-3.8V5.3l3.8-3.8ZM8 4.6v4.2M8 11.2v.1'],
} as const;

/** A box that stands out from the text. `danger` is for steps that can lose something. */
export function Note({ kind = 'info', children }: { kind?: keyof typeof NOTES; children: ReactNode }) {
  const [label, icon] = NOTES[kind];
  return (
    <div className={`doc-note ${kind}`} role="note" aria-label={label}>
      <svg viewBox="0 0 16 16" aria-hidden="true"><path d={icon} /></svg>
      <div>{children}</div>
    </div>
  );
}

/** Commands or code, with a button that copies all of it. */
export function Code({ children }: { children: string }) {
  const [copied, setCopied] = useState(false);
  useEffect(() => {
    if (!copied) return;
    const t = setTimeout(() => setCopied(false), 2000);
    return () => clearTimeout(t);
  }, [copied]);
  return (
    <div className="doc-code">
      <pre tabIndex={0}><code>{children}</code></pre>
      <button type="button" className="copy" onClick={() => copyText(children, () => setCopied(true))}>
        <svg viewBox="0 0 16 16" aria-hidden="true">{copied ? <path d="m3 8.5 3.5 3.5L13 4.5" /> : <path d="M6 5.5h7.5v8H6zM10.5 5.5V2.5H2.5v8H6" />}</svg>
        <span aria-live="polite">{copied ? 'Copied' : 'Copy'}</span>
      </button>
    </div>
  );
}

/** One choice inside `Tabs`. */
export const Tab = ({ children }: { name: string; children: ReactNode }) => <>{children}</>;

/** Steps that differ, such as by browser or system. Starts on the tab named after the reader's own, if there is one. */
export function Tabs({ label, children }: { label: string; children: ReactNode }) {
  const tabs = Children.toArray(children).filter(isValidElement) as ReactElement<{ name: string; children: ReactNode }>[];
  const [on, setOn] = useState(0);
  const id = useId();
  const names = tabs.map(t => t.props.name).join();
  useEffect(() => {
    const agent = navigator.userAgent;
    const mine = [/Firefox\//.test(agent) && 'Firefox', /Windows/.test(agent) && 'Windows', /Macintosh/.test(agent) && 'Mac'];
    const found = names.split(',').findIndex(n => mine.includes(n));
    if (found > 0) setOn(found);
  }, [names]);
  const move = (e: KeyboardEvent<HTMLDivElement>) => {
    const step = { ArrowRight: 1, ArrowLeft: -1 }[e.key];
    if (!step) return;
    e.preventDefault();
    const next = (on + step + tabs.length) % tabs.length;
    setOn(next);
    (e.currentTarget.children[next] as HTMLElement).focus();
  };
  return (
    <div className="doc-tabs">
      <div role="tablist" aria-label={label} onKeyDown={move}>
        {tabs.map((t, i) => <button type="button" role="tab" key={t.props.name} id={`${id}-t${i}`} aria-controls={`${id}-p${i}`} aria-selected={i === on} tabIndex={i === on ? 0 : -1} onClick={() => setOn(i)}>{t.props.name}</button>)}
      </div>
      {tabs.map((t, i) => <div role="tabpanel" key={t.props.name} id={`${id}-p${i}`} aria-labelledby={`${id}-t${i}`} hidden={i !== on}>{t}</div>)}
    </div>
  );
}
