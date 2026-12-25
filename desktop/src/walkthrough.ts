export interface Step { left: number; right: number; best: number }

// Sliding-window positions for the worked example. Same steps as the website's ProblemPage, which does not export them.
export function windowSteps(s: string): Step[] {
  const seen = new Set<string>();
  const out: Step[] = [];
  let left = 0, best = 0;
  for (let right = 0; right < s.length; right++) {
    while (seen.has(s[right])) seen.delete(s[left++]);
    seen.add(s[right]);
    best = Math.max(best, right - left + 1);
    out.push({ left, right, best });
  }
  return out;
}
