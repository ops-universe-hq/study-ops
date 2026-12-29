class Solution:
    def minimumDeletions(self, word, k):
        from collections import Counter
        counts = Counter(word).values()
        return min(sum(x if x<lo else max(0,x-lo-k) for x in counts) for lo in counts)
