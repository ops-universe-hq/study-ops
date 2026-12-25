import { useEffect, useState } from 'react';
import { Channel, invoke } from '@tauri-apps/api/core';

// Mirrors AppInfo in src-tauri/src/lib.rs. All calls into Rust go through this file.
export interface AppInfo { version: string; os: string; arch: string }

export function useAppInfo() {
  const [info, setInfo] = useState<AppInfo | null>(null);
  useEffect(() => { invoke<AppInfo>('app_info').then(setInfo, console.error); }, []);
  return info;
}

// A newer library than the one inside the app. Mirrors src-tauri/src/library.rs.
export interface Stamp { format: number; made: number; hash: string }
export const downloadedLibrary = (bundled: Stamp) => invoke<string | null>('downloaded_library', { bundled });
/** `problems` is set when a newer library was downloaded, and `app` when a newer version of the app is out. */
export interface News { problems: number | null; app: string | null }
export const refreshLibrary = (current: Stamp) => invoke<News>('refresh_library', { current });

/** Installs the newest version and restarts the app, so it only returns if that fails. */
export function installUpdate(onPercent: (percent: number) => void) {
  const channel = new Channel<number>();
  channel.onmessage = onPercent;
  return invoke<void>('install_update', { onProgress: channel });
}

export const loadSaved = () => invoke<string[]>('saved_problems');
export const setSaved = (id: string, saved: boolean) => invoke<void>('set_saved', { id, saved });

// Unlocks the assistant. Mirrors src-tauri/src/licence.rs, which also checks it for every question.
export type Licence = { state: 'none' } | { state: 'active' | 'ended'; number: number; until: string };
export const getLicence = () => invoke<Licence>('licence');
export const addLicence = (key: string) => invoke<Licence>('add_licence', { key });
export const removeLicence = () => invoke<void>('remove_licence');

// The assistant. Mirrors src-tauri/src/assistant. Keys go in and never come back out.
export interface Provider {
  id: string;
  name: string;
  /** `app` can only be handed a question; the others answer here. */
  group: 'tool' | 'local' | 'key' | 'app';
  ready: boolean;
  problem: string | null;
  get: string;
}
export interface Model { id: string; name: string }
export interface Question {
  id: string;
  provider: string;
  model: string | null;
  problem: string;
  turns: { role: 'user' | 'assistant'; text: string }[];
}
export const listProviders = () => invoke<Provider[]>('providers');
export const listModels = (provider: string) => invoke<Model[]>('models', { provider });
export const connect = (provider: string, key: string, url: string | null) => invoke<void>('connect', { provider, key, url });
export const disconnect = (provider: string) => invoke<void>('disconnect', { provider });
export function ask(question: Question, onText: (text: string) => void) {
  const channel = new Channel<string>();
  channel.onmessage = onText;
  return invoke<{ note: string | null }>('ask', { ...question, onText: channel });
}
export const stop = (id: string) => invoke<void>('stop', { id });
export const openInClaude = (problem: string, question: string) => invoke<void>('open_in_claude', { problem, question });

export function describe({ version, os, arch }: AppInfo) {
  const system = os === 'macos' ? `macOS, ${arch === 'aarch64' ? 'Apple silicon' : 'Intel'}` : os === 'windows' ? 'Windows' : os;
  return `Version ${version} for ${system}`;
}
