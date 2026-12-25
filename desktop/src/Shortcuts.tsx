import Dialog from './Dialog';
import { shortcut } from './platform';

const KEYS: [string, string[]][] = [
  ['Search or jump to anything', [shortcut('K')]],
  ['Move through the list', ['↑', '↓', 'J', 'K']],
  ['First or last problem', ['Home', 'End']],
  ['Move into the reader', ['↵']],
  ['Back to the list', ['Esc']],
  ['Filter the list', ['/', shortcut('F')]],
  ['Switch solution language', ['1', '2', '3', '4']],
  ['Copy the code', ['C']],
  ['Ask the assistant, or go back to the solution', ['A']],
  ['Save or unsave the problem', ['S']],
  ['Undo removing a saved problem', [shortcut('Z')]],
  ['Show or hide the sidebar', [shortcut('B')]],
  ['This list', ['?']],
];

export default function Shortcuts({ open, onClose }: { open: boolean; onClose: () => void }) {
  return (
    <Dialog open={open} onClose={onClose} label="Keyboard shortcuts" className="sheet shortcuts">
      <h2>Keyboard shortcuts</h2>
      <dl>{KEYS.map(([what, keys]) => <div key={what}><dt>{what}</dt><dd>{keys.map(k => <kbd key={k}>{k}</kbd>)}</dd></div>)}</dl>
      <div className="sheet-end"><button type="button" className="btn ghost" onClick={onClose}>Close</button></div>
    </Dialog>
  );
}
