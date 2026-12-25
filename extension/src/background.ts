import { retry, sync } from './sync.ts';
import type { Message } from './types.ts';

chrome.runtime.onMessage.addListener((message: Message, sender, reply) => {
  if (sender.id !== chrome.runtime.id) return;
  const work = message.type === 'sync' ? sync(message.submission) : retry();
  work.then(reply, error => reply({ status: 'failed', message: `Not synced: ${error instanceof Error ? error.message : String(error)}` }));
  return true; // Keeps the channel open for the reply.
});

// Chrome lets content scripts read local storage unless told otherwise. Firefox has no such setting.
void chrome.storage.local.setAccessLevel?.({ accessLevel: 'TRUSTED_CONTEXTS' });

chrome.runtime.onInstalled.addListener(({ reason }) => {
  if (reason === 'install') void chrome.runtime.openOptionsPage();
});

chrome.runtime.onStartup.addListener(() => { void retry(); });
