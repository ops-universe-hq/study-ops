import { useLayoutEffect, useRef, type ReactNode } from 'react';

interface Props { open: boolean; onClose: () => void; label: string; className: string; children: ReactNode }

// The native <dialog> traps focus, closes on Esc and gives focus back to where it was.
// `open` leads and the element follows. The browser can send "close" half a second late, so waiting
// for it would leave the app deaf to keys, and a late one must not shut a dialog that has reopened.
export default function Dialog({ open, onClose, label, className, children }: Props) {
  const ref = useRef<HTMLDialogElement>(null);
  useLayoutEffect(() => {
    const d = ref.current!;
    if (open && !d.open) d.showModal();
    if (!open && d.open) d.close();
  }, [open]);
  return (
    <dialog ref={ref} className={className} aria-label={label}
      onCancel={e => { e.preventDefault(); onClose(); }}
      onClose={e => { if (!e.currentTarget.open) onClose(); }}
      onClick={e => { if (e.target === e.currentTarget) onClose(); }}>
      {children}
    </dialog>
  );
}
