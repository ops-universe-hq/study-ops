from collections import Counter

class Solution:
    def sameFreq(self, s: str) -> bool:
        counts = Counter(s)
        freq_counts = Counter(counts.values())
        if len(freq_counts) == 1:
            return True
        if len(freq_counts) != 2:
            return False
        (f1, n1), (f2, n2) = sorted(freq_counts.items())
        return (f1 == 1 and n1 == 1) or (f2 == f1 + 1 and n2 == 1)
