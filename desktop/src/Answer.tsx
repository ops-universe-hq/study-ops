import { memo, useState, type ReactElement } from 'react';
import Markdown, { type Components } from 'react-markdown';
import remarkGfm from 'remark-gfm';
import hljs from 'highlight.js/lib/core';
import '@site/components/CodeTabs'; // registers the languages
import { copyText } from '@site/lib/hooks';

const NAMES: Record<string, string> = { cpp: 'C++', py: 'Python', python: 'Python', js: 'JavaScript', javascript: 'JavaScript', java: 'Java' };

function Code({ language, text }: { language: string; text: string }) {
  const [copied, setCopied] = useState(false);
  const known = hljs.getLanguage(language);
  return (
    <div className="code">
      <div className="tabs">
        <span className="code-name">{NAMES[language] ?? (language || 'Text')}</span>
        <button type="button" className="copy" onClick={() => copyText(text, () => { setCopied(true); setTimeout(() => setCopied(false), 2000); })}>{copied ? 'Copied' : 'Copy'}</button>
      </div>
      {/* highlight.js escapes the text it is given, so an answer cannot add its own HTML. */}
      <pre tabIndex={0}>{known ? <code className="hljs" dangerouslySetInnerHTML={{ __html: hljs.highlight(text, { language }).value }} /> : <code>{text}</code>}</pre>
    </div>
  );
}

const COMPONENTS: Components = {
  pre: ({ children }) => {
    const { className = '', children: text } = (children as ReactElement<{ className?: string; children?: unknown }>).props;
    return <Code language={/language-([\w+#-]+)/.exec(className)?.[1].toLowerCase().replace('c++', 'cpp') ?? ''} text={String(text ?? '').replace(/\n$/, '')} />;
  },
  // An answer sits under the problem's own title, so its headings start lower.
  h1: ({ children }) => <h3>{children}</h3>,
  h2: ({ children }) => <h3>{children}</h3>,
  h3: ({ children }) => <h4>{children}</h4>,
  table: ({ children }) => <div className="table-scroll"><table>{children}</table></div>,
};
const PLUGINS = [remarkGfm];

// Raw HTML in an answer is shown as text, and pictures are left out: loading one would contact its server.
export default memo(function Answer({ text }: { text: string }) {
  return <div className="answer"><Markdown remarkPlugins={PLUGINS} components={COMPONENTS} disallowedElements={['img']}>{text}</Markdown></div>;
});
