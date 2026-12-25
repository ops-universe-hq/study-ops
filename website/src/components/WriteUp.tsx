import type { ReactNode } from 'react';

const inline = (s: string): ReactNode[] => s.split(/(`[^`]+`)/).map((x, i) => (x.length > 2 && x.startsWith('`') ? <code key={i}>{x.slice(1, -1)}</code> : x));

// Shows the text of a problem's README: headings, paragraphs, lists and `code`. Nothing is inserted as HTML.
export default function WriteUp({ text }: { text: string }) {
  return <>{text.split(/\n{2,}/).filter(Boolean).map((block, i) => {
    if (block.startsWith('## ')) return <h2 key={i}>{inline(block.slice(3))}</h2>;
    if (block.startsWith('### ')) return <h3 key={i}>{inline(block.slice(4))}</h3>;
    const bullet = /^(-|\d+\.) /.exec(block);
    if (!bullet) return <p key={i}>{inline(block.replace(/\n/g, ' '))}</p>;
    const items = block.split(/\n(?=(?:-|\d+\.) )/).map((x, n) => <li key={n}>{inline(x.replace(/^(-|\d+\.) /, '').replace(/\s*\n\s*/g, ' '))}</li>);
    return bullet[1] === '-' ? <ul key={i}>{items}</ul> : <ol key={i}>{items}</ol>;
  })}</>;
}
