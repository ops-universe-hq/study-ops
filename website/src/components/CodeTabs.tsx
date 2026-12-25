import { useEffect, useMemo, useState } from 'react';
import hljs from 'highlight.js/lib/core';
import cpp from 'highlight.js/lib/languages/cpp';
import python from 'highlight.js/lib/languages/python';
import javascript from 'highlight.js/lib/languages/javascript';
import java from 'highlight.js/lib/languages/java';
import sql from 'highlight.js/lib/languages/sql';
import bash from 'highlight.js/lib/languages/bash';
import { ORIGINS, TAB_LABELS } from '../data/site';
import type { Lang, Solution } from '../data/types';
import { copyText } from '../lib/hooks';

hljs.registerLanguage('cpp', cpp);
hljs.registerLanguage('python', python);
hljs.registerLanguage('javascript', javascript);
hljs.registerLanguage('java', java);
hljs.registerLanguage('sql', sql);
hljs.registerLanguage('bash', bash);
const HL: Record<Lang, string> = { cpp: 'cpp', py: 'python', js: 'javascript', java: 'java', sql: 'sql', sh: 'bash' };

// One tab per solution. A language's other versions are numbered from 2.
const tabNames = (solutions: Solution[]) => solutions.map((s, i) => {
  const n = solutions.slice(0, i + 1).filter(x => x.lang === s.lang).length;
  return TAB_LABELS[s.lang] + (n > 1 ? `, version ${n}` : '');
});

export default function CodeTabs({ solutions }: { solutions: Solution[] }) {
  const [i, setI] = useState(0);
  const [copied, setCopied] = useState(false);
  useEffect(() => {
    if (!copied) return;
    const t = setTimeout(() => setCopied(false), 2000);
    return () => clearTimeout(t);
  }, [copied]);
  const { code, lang, origin } = solutions[i];
  const names = tabNames(solutions);
  // highlight.js escapes the code, so putting its HTML on the page is safe.
  const html = useMemo(() => hljs.highlight(code, { language: HL[lang] }).value, [code, lang]);
  return (
    <div className="code">
      <div className="tabs">
        <div className="tab-list" role="tablist" aria-label="Solutions">
        {names.map((name, n) => (
          <button type="button" role="tab" key={name} aria-selected={n === i} onClick={() => { setI(n); setCopied(false); }}>{name}</button>
        ))}
        </div>
        <button type="button" className="copy" onClick={() => copyText(code, () => setCopied(true))}>
          <svg viewBox="0 0 16 16" aria-hidden="true">{copied ? <path d="m3 8.5 3.5 3.5L13 4.5" /> : <path d="M6 5.5h7.5v8H6zM10.5 5.5V2.5H2.5v8H6" />}</svg>
          <span aria-live="polite">{copied ? 'Copied' : 'Copy'}</span>
        </button>
      </div>
      <pre role="tabpanel" tabIndex={0} aria-label={`${names[i]} solution`}><code className="hljs" dangerouslySetInnerHTML={{ __html: html }} /></pre>
      {origin && <p className="code-foot">{ORIGINS[origin]}</p>}
    </div>
  );
}
