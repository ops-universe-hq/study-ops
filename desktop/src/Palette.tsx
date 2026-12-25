import { useEffect, useLayoutEffect, useMemo, useRef, useState, type KeyboardEvent } from 'react';
import { flushSync } from 'react-dom';
import { search, type Command, type Context } from './commands';
import Dialog from './Dialog';
import Icon from './Icon';

export default function Palette({ open, onClose, context }: { open: boolean; onClose: () => void; context: Context }) {
  const [query, setQuery] = useState('');
  const [index, setIndex] = useState(0);
  const input = useRef<HTMLInputElement>(null);
  const groups = useMemo(() => (open ? search(query, context) : []), [open, query, context]);
  const items = groups.flatMap(g => g.items);
  const active = items[Math.min(index, items.length - 1)];

  // In the same step as opening, so the first letters typed are never lost.
  useLayoutEffect(() => { if (open) { setQuery(''); setIndex(0); input.current?.focus(); } }, [open]);
  useEffect(() => { if (active) document.getElementById(`cmd-${active.id}`)?.scrollIntoView({ block: 'nearest' }); }, [active]);

  const run = (c: Command) => {
    // Close first: the dialog hands focus back, and the command may then move it.
    flushSync(onClose);
    c.run();
  };
  const onKeyDown = (e: KeyboardEvent) => {
    if (e.nativeEvent.isComposing || !items.length) return;
    const at = items.indexOf(active);
    if (e.key === 'ArrowDown') setIndex((at + 1) % items.length);
    else if (e.key === 'ArrowUp') setIndex((at - 1 + items.length) % items.length);
    else if (e.key === 'Enter') run(active);
    else return;
    e.preventDefault();
  };

  return (
    <Dialog open={open} onClose={onClose} label="Search or jump" className="sheet palette">
      <div className="palette-search">
        <Icon name="search" />
        <input ref={input} type="text" role="combobox" aria-expanded="true" aria-controls="palette-list" aria-autocomplete="list"
          aria-activedescendant={active && `cmd-${active.id}`} aria-label="Search problems, filters and actions"
          placeholder="Search problems, filters and actions" autoComplete="off" spellCheck={false}
          value={query} onChange={e => { setQuery(e.target.value); setIndex(0); }} onKeyDown={onKeyDown} />
      </div>
      <div className="palette-list" id="palette-list" role="listbox" aria-label="Results">
        {groups.map(g => (
          <div key={g.name} role="group" aria-label={g.name}>
            <div className="palette-group" aria-hidden="true">{g.name}</div>
            {g.items.map(c => (
              <div key={c.id} id={`cmd-${c.id}`} className="palette-item" role="option" aria-selected={c === active}
                onMouseMove={() => { if (c !== active) setIndex(items.indexOf(c)); }} onClick={() => run(c)}>
                <span>{c.label}</span>
                {c.on && <span className="palette-on"><Icon name="check" /><span className="sr">On</span></span>}
                {c.note && <small>{c.note}</small>}
                {c.keys && <kbd>{c.keys}</kbd>}
              </div>
            ))}
          </div>
        ))}
        {open && !items.length && <p className="palette-none" role="status">No matches for “{query.trim()}”.</p>}
      </div>
      <div className="palette-foot" aria-hidden="true"><span><kbd>↑</kbd><kbd>↓</kbd> Move</span><span><kbd>↵</kbd> Choose</span><span><kbd>Esc</kbd> Close</span></div>
    </Dialog>
  );
}
