class Solution:
    def topKFreq(self, arr, k):
        from collections import Counter
        c = Counter(arr)
        return sorted(c,key=lambda x:(c[x],x),reverse=True)[:k]
