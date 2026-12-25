import { useMemo, useState } from 'react';
import hljs from 'highlight.js/lib/core';
import cpp from 'highlight.js/lib/languages/cpp';
import python from 'highlight.js/lib/languages/python';
import javascript from 'highlight.js/lib/languages/javascript';
import java from 'highlight.js/lib/languages/java';
import sql from 'highlight.js/lib/languages/sql';
import bash from 'highlight.js/lib/languages/bash';
import { TAB_LABELS } from '../data/site';
import type { Lang } from '../data/types';
import { copyText } from '../lib/hooks';

hljs.registerLanguage('cpp', cpp);
hljs.registerLanguage('python', python);
hljs.registerLanguage('javascript', javascript);
hljs.registerLanguage('java', java);
hljs.registerLanguage('sql', sql);
hljs.registerLanguage('bash', bash);
const HL: Record<Lang, string> = { cpp: 'cpp', py: 'python', js: 'javascript', java: 'java', sql: 'sql', sh: 'bash' };

export default function CodeTabs({ code }: { code: Partial<Record<Lang, string>> }) {
  const langs = Object.keys(code) as Lang[];
  const [lang, setLang] = useState<Lang>(langs[0]);
  const [copied, setCopied] = useState(false);
  // highlight.js escapes the code, so putting its HTML on the page is safe.
  const html = useMemo(() => hljs.highlight(code[lang]!, { language: HL[lang] }).value, [code, lang]);
  return (
    <div className="code">
      <div className="tabs">
        <div className="tab-list" role="tablist" aria-label="Solution language">
        {langs.map(l => (
          <button type="button" role="tab" key={l} aria-selected={l === lang} onClick={() => { setLang(l); setCopied(false); }}>{TAB_LABELS[l]}</button>
        ))}
        </div>
        <button type="button" className="copy" onClick={() => copyText(code[lang]!, () => setCopied(true))}>{copied ? 'Copied' : 'Copy'}</button>
      </div>
      <pre role="tabpanel" tabIndex={0} aria-label={`${TAB_LABELS[lang]} solution`}><code className="hljs" dangerouslySetInnerHTML={{ __html: html }} /></pre>
    </div>
  );
}
