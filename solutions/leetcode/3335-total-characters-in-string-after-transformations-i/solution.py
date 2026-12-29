class Solution:
    def lengthAfterTransformations(self, s, t):
        from collections import Counter
        freq = Counter(s)
        counts = [freq[chr(97+i)] for i in range(26)]
        mod = 1000000007
        for _ in range(t):
            counts = [counts[-1]]+counts[:-1]
            counts[1] = (counts[1]+counts[0])%mod
        return sum(counts)%mod
