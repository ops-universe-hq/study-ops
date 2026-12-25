import type { Submission } from '../src/types.ts';
import type { FakeGitHub } from './fake-github.ts';

export const submission = (over: Partial<Submission> = {}): Submission => ({
  platform: 'leetcode', id: '101', number: 1, slug: 'two-sum', title: 'Two Sum', url: 'https://leetcode.com/problems/two-sum/',
  difficulty: 'Easy', topics: ['Array', 'Hash Table'], extension: 'py', code: 'class Solution:\n    pass', ...over,
});

export function useFakeGitHub(hub: FakeGitHub) {
  globalThis.fetch = (async (input: string, init: RequestInit = {}) => {
    const { pathname, search } = new URL(input);
    const body = typeof init.body === 'string' ? JSON.parse(init.body) : undefined;
    const { status, json } = hub.handle(init.method ?? 'GET', pathname + search, new Headers(init.headers).get('authorization'), body);
    return Response.json(json, { status });
  }) as typeof fetch;
}

/** An in-memory chrome.storage.local. */
export function useFakeStorage(data: Record<string, unknown> = {}) {
  (globalThis as any).chrome = {
    storage: { local: {
      get: async (key: string) => (key in data ? { [key]: structuredClone(data[key]) } : {}),
      set: async (items: object) => void Object.assign(data, structuredClone(items)),
      remove: async (key: string) => { delete data[key]; },
    } },
    action: { setBadgeText: async () => {} },
  };
  return data;
}
