class Solution:
    def topKFrequent(self,words,k):
        from collections import Counter
        counts=Counter(words)
        return sorted(counts,key=lambda w:(-counts[w],w))[:k]
