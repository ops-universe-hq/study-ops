class Solution:
    def prefixConnected(self, words, k):
        from collections import Counter
        counts = Counter(w[:k] for w in words if len(w)>=k)
        return sum(n>=2 for n in counts.values())
