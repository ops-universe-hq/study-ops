// The only place the interface asks which system it is on: window buttons and shortcut keys differ.
export const isMac = /mac/i.test(navigator.platform);

export const shortcut = (key: string) => (isMac ? `⌘${key}` : `Ctrl+${key}`);

// On macOS, Ctrl+K, Ctrl+F and Ctrl+B are text-editing keys, so only Cmd counts there.
export const hasMod = (e: KeyboardEvent) => (isMac ? e.metaKey && !e.ctrlKey : e.ctrlKey && !e.metaKey);
