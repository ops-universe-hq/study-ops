const CSS = `
  div { position: fixed; right: 20px; bottom: 20px; z-index: 2147483647; max-width: 340px; padding: 12px 16px;
    border-radius: 10px; border: 1px solid #343c5e; border-left: 4px solid #34d399; background: #151a2e; color: #e9eaf6;
    font: 14px/1.45 system-ui, sans-serif; box-shadow: 0 12px 32px rgba(0, 0, 0, .35); }
  div.warn { border-left-color: #fbbf24; }
  a { color: #b4a9ff; margin-left: 8px; }`;

let current: HTMLElement | undefined;

/** Shows a short message in the corner of the page, isolated from the page's own styles. */
export function toast(text: string, kind: 'ok' | 'warn', link?: string) {
  current?.remove();
  const host = document.createElement('study-ops-toast');
  const root = host.attachShadow({ mode: 'open' });
  const style = document.createElement('style');
  style.textContent = CSS;
  const box = document.createElement('div');
  box.className = kind;
  box.setAttribute('role', 'status');
  box.textContent = text;
  if (link) {
    const a = document.createElement('a');
    a.href = link;
    a.target = '_blank';
    a.rel = 'noopener';
    a.textContent = 'View';
    box.append(a);
  }
  root.append(style, box);
  document.documentElement.append(host);
  current = host;
  setTimeout(() => host.remove(), kind === 'ok' ? 6000 : 12000);
}
