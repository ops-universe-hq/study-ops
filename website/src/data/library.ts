/// <reference path="./virtual-library.d.ts" />
import { PARTS, PROBLEMS } from 'virtual:library';
import type { Entry, Problem } from './types';

// Every problem in solutions/. A problem that is still a draft has an empty summary, pattern and time.
export const LIBRARY: Problem[] = PROBLEMS.map(p => ({ pattern: '', time: '', summary: '', ...p }));

export const solvedOn = (platform: string) => LIBRARY.filter(p => p.platform === platform && !p.wanted).length;

/** Loads a problem's write-up and code, or null for the samples that aren't in solutions/ yet. */
export const loadEntry = async (p: Problem): Promise<Entry | null> => (p.part ? (await PARTS[p.part]()).default[p.id] : null);
