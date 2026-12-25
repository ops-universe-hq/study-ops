class Solution:
    def maxDifference(self, s: str) -> int:
        from collections import Counter
        freq = Counter(s)

        odd_freqs = [f for f in freq.values() if f % 2 == 1]
        even_freqs = [f for f in freq.values() if f % 2 == 0]

        return max(o - e for o in odd_freqs for e in even_freqs)
