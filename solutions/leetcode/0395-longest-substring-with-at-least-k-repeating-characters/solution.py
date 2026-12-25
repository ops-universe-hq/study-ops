from collections import Counter

class Solution:
    def longestSubstring(self, s: str, k: int) -> int:
        if len(s) < k:
            return 0

        count = Counter(s)

        for char, freq in count.items():
            if freq < k:
                return max(self.longestSubstring(sub, k) for sub in s.split(char))

        return len(s)
