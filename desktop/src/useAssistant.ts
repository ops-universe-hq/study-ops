import { useCallback, useEffect, useRef, useState } from 'react';
import { FEATURE } from '@site/data/problems';
import { LANGS, platformName } from '@site/data/site';
import type { Problem } from '@site/data/types';
import { ask, getLicence, listModels, listProviders, stop, type Licence, type Model, type Provider } from './native';

export interface Exchange {
  id: string;
  question: string;
  answer: string;
  /** Who answered. */
  by: string;
  state: 'writing' | 'done' | 'failed';
  /** An error, or something to know about the answer. */
  note?: string;
}

const PROVIDER_KEY = 'study-ops-ai';
const modelKey = (provider: string) => `study-ops-ai-model-${provider}`;
/** Used until the student picks another. Services without one here start on their newest model. */
const PREFERRED: Record<string, string> = { anthropic: 'claude-opus-5-6' };

/** What the AI is told about a problem. */
export function describeProblem(p: Problem) {
  const known: [string, string | undefined][] = [
    ['Title', p.title],
    ['From', `${platformName(p.platform)}${p.num ? ` #${p.num}` : ''}${p.url ? ` (${p.url})` : ''}`],
    ['Difficulty', p.diff],
    ['Topics', p.topics.join(', ')],
    ['Pattern used in study-ops', p.pattern],
    ['Time in study-ops', p.time],
    ['Languages in study-ops', p.langs.map(l => LANGS[l]).join(', ')],
    ['Summary', p.summary],
  ];
  const facts = known.filter(([, value]) => value).map(([name, value]) => `${name}: ${value}`);
  if (p.id === FEATURE.id) facts.push(`study-ops approach: ${FEATURE.approach.join(' ')} ${FEATURE.why}`);
  return facts.join('\n');
}

export function useAssistant(open: boolean) {
  const [providers, setProviders] = useState<Provider[] | null>(null);
  const [licence, setLicence] = useState<Licence | null>(null);
  const [licenceError, setLicenceError] = useState<string | null>(null);
  const [chosen, setChosen] = useState(() => localStorage.getItem(PROVIDER_KEY));
  const [models, setModels] = useState<Model[]>([]);
  const [model, setModel] = useState<string | null>(null);
  const [modelError, setModelError] = useState<string | null>(null);
  const [loadingModels, setLoadingModels] = useState(false);
  const [chats, setChats] = useState<Record<string, Exchange[]>>({});

  const usable = (providers ?? []).filter(p => p.ready && p.group !== 'app');
  const provider = usable.find(p => p.id === chosen) ?? usable[0];

  const refreshLicence = useCallback(() => getLicence().then(l => { setLicence(l); setLicenceError(null); }, e => setLicenceError(String(e))), []);
  const refresh = useCallback(() => Promise.all([
    refreshLicence(),
    listProviders().then(setProviders, e => { console.error(e); setProviders([]); }),
  ]).then(() => {}), [refreshLicence]);
  // Not at start-up: looking for keys can make the system ask for permission.
  useEffect(() => { if (open) refresh(); }, [open, refresh]);

  const providerId = provider?.id;
  const hasModels = !!provider && provider.group !== 'tool';
  const [attempt, setAttempt] = useState(0);
  useEffect(() => {
    setModels([]); setModel(null); setModelError(null);
    if (!providerId || !hasModels) return;
    let current = true;
    setLoadingModels(true);
    listModels(providerId).then(list => {
      if (!current) return;
      const has = (id: string | null | undefined) => (list.some(m => m.id === id) ? id! : null);
      setModels(list);
      setModel(has(localStorage.getItem(modelKey(providerId))) ?? has(PREFERRED[providerId]) ?? list[0]?.id ?? null);
      if (!list.length) setModelError('There are no models to use here yet.');
    }, e => { if (current) setModelError(String(e)); }).finally(() => { if (current) setLoadingModels(false); });
    return () => { current = false; };
  }, [providerId, hasModels, attempt]);

  const chooseProvider = (id: string) => { localStorage.setItem(PROVIDER_KEY, id); setChosen(id); };
  const chooseModel = (id: string) => { if (providerId) localStorage.setItem(modelKey(providerId), id); setModel(id); };
  const canAsk = !!provider && (!hasModels || !!model);

  const update = (problem: string, id: string, change: (e: Exchange) => Exchange) =>
    setChats(all => ({ ...all, [problem]: (all[problem] ?? []).map(e => (e.id === id ? change(e) : e)) }));

  const send = (p: Problem, question: string, retry?: string) => {
    const before = (chats[p.id] ?? []).filter(e => e.id !== retry);
    if (!provider || !canAsk || before.some(e => e.state === 'writing')) return;
    const id = crypto.randomUUID();
    const by = models.find(m => m.id === model)?.name ?? provider.name;
    setChats(all => ({ ...all, [p.id]: [...before, { id, question, answer: '', by, state: 'writing' }] }));

    // Only finished exchanges are sent back, so a failed one cannot confuse the next answer.
    const turns = before.filter(e => e.state === 'done' && e.answer.trim())
      .flatMap(e => [{ role: 'user' as const, text: e.question }, { role: 'assistant' as const, text: e.answer }]);
    // Pieces can arrive faster than the screen draws, so they are added once a frame.
    let waiting = '';
    let frame = 0;
    const flush = () => {
      cancelAnimationFrame(frame);
      frame = 0;
      const text = waiting;
      waiting = '';
      if (text) update(p.id, id, e => ({ ...e, answer: e.answer + text }));
    };
    ask({ id, provider: provider.id, model, problem: describeProblem(p), turns: [...turns, { role: 'user', text: question }] },
      text => { waiting += text; frame ||= requestAnimationFrame(flush); })
      .then(({ note }) => { flush(); update(p.id, id, e => ({ ...e, state: 'done', note: note ?? undefined })); },
        error => { flush(); update(p.id, id, e => ({ ...e, state: 'failed', note: String(error) })); });
  };

  const latest = useRef(chats);
  latest.current = chats;
  const stopAnswer = (p: Problem) => { const e = latest.current[p.id]?.find(x => x.state === 'writing'); if (e) stop(e.id); };
  const clear = (p: Problem) => { stopAnswer(p); setChats(all => ({ ...all, [p.id]: [] })); };

  return {
    licence, setLicence, licenceError, refreshLicence, providers, usable, provider, chooseProvider, refresh,
    models, model, chooseModel, modelError, loadingModels, retryModels: () => { refresh(); setAttempt(n => n + 1); },
    chat: (p: Problem) => chats[p.id] ?? [], canAsk, send, stop: stopAnswer, clear,
    hasClaudeApp: !!providers?.some(p => p.group === 'app'),
  };
}
export type AssistantState = ReturnType<typeof useAssistant>;
