import { useEffect, useState } from 'react';
import { invoke } from '@tauri-apps/api/core';

// Mirrors AppInfo in src-tauri/src/lib.rs. All calls into Rust go through this file.
export interface AppInfo { version: string; os: string; arch: string }

export function useAppInfo() {
  const [info, setInfo] = useState<AppInfo | null>(null);
  useEffect(() => { invoke<AppInfo>('app_info').then(setInfo, console.error); }, []);
  return info;
}

export const loadSaved = () => invoke<string[]>('saved_problems');
export const setSaved = (id: string, saved: boolean) => invoke<void>('set_saved', { id, saved });

export function describe({ version, os, arch }: AppInfo) {
  const system = os === 'macos' ? `macOS, ${arch === 'aarch64' ? 'Apple silicon' : 'Intel'}` : os === 'windows' ? 'Windows' : os;
  return `Version ${version} for ${system}`;
}
