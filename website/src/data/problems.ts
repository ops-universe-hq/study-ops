// Every problem in ../solutions, read by scripts/build-data.mjs. To change one, edit its README there.
import raw from './generated/problems.json';
import type { Difficulty, Feature, Lang, PlatformId, Problem } from './types';

type Row = [id: string, num: number | null, title: string, diff: number, topics: string[], pattern: string, langs: Lang[], time: string, summary: string, url: string | 0 | 1, folder: string, explained: 0 | 1];
const DIFF: Difficulty[] = ['Easy', 'Medium', 'Hard'];

export const PROBLEMS: Problem[] = (raw as unknown as Row[]).map(([id, num, title, diff, topics, pattern, langs, time, summary, url, folder, explained]) => ({
  id, platform: id.split('-')[1] as PlatformId, num, title, diff: DIFF[diff], topics, pattern, langs, time, summary, folder,
  url: url === 1 ? `https://leetcode.com/problems/${id.slice(11)}/` : url || undefined,
  explained: !!explained,
  wanted: !langs.length,
}));

export const FEATURE: Feature = {
  "id": "p-leetcode-longest-substring-without-repeating-characters",
  "example": "dvdf",
  "approach": [
    "Keep a window of characters, from left to right, that holds no repeats, and a set of what is inside it.",
    "Move right one step at a time. If the new character is already in the window, drop characters from the left until it is not.",
    "Add the new character and record the window length if it is the longest so far."
  ],
  "why": "Each character enters the window once and leaves it at most once, so the work is linear in the length of the string.",
  "time": "O(n)",
  "space": "O(k), where k is the size of the character set",
  "code": {
    "cpp": "class Solution {\npublic:\n    int lengthOfLongestSubstring(string s) {\n        unordered_set<char> window;\n\n        int left = 0;\n        int maxLength = 0;\n\n        for (int right = 0; right < s.size(); right++) {\n\n            // Shrink the window until duplicate is removed\n            while (window.count(s[right])) {\n                window.erase(s[left]);\n                left++;\n            }\n\n            // Add current character\n            window.insert(s[right]);\n\n            // Update answer\n            maxLength = max(maxLength, right - left + 1);\n        }\n\n        return maxLength;\n    }\n};",
    "py": "class Solution:\n    def lengthOfLongestSubstring(self, s: str) -> int:\n        window = set()\n        left = best = 0\n        for right, ch in enumerate(s):\n            # Shrink the window until the duplicate is gone\n            while ch in window:\n                window.remove(s[left])\n                left += 1\n            window.add(ch)\n            best = max(best, right - left + 1)\n        return best",
    "js": "/**\n * @param {string} s\n * @return {number}\n */\nfunction lengthOfLongestSubstring(s) {\n  const window = new Set();\n  let left = 0, best = 0;\n  for (let right = 0; right < s.length; right++) {\n    // Shrink the window until the duplicate is gone\n    while (window.has(s[right])) {\n      window.delete(s[left]);\n      left++;\n    }\n    window.add(s[right]);\n    best = Math.max(best, right - left + 1);\n  }\n  return best;\n}\n\nmodule.exports = { lengthOfLongestSubstring };",
    "java": "class Solution {\n    public int lengthOfLongestSubstring(String s) {\n        Set<Character> window = new HashSet<>();\n        int left = 0, best = 0;\n        for (int right = 0; right < s.length(); right++) {\n            char c = s.charAt(right);\n            // Shrink the window until the duplicate is gone\n            while (window.contains(c)) {\n                window.remove(s.charAt(left));\n                left++;\n            }\n            window.add(c);\n            best = Math.max(best, right - left + 1);\n        }\n        return best;\n    }\n}"
  }
};
