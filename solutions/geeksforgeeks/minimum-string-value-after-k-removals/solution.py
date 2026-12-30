class Solution:
    def minValue(self, s, k):
        from collections import Counter
        from heapq import heapify, heapreplace
        h = [-v for v in Counter(s).values()]
        heapify(h)
        for _ in range(min(k,len(s))):
            heapreplace(h,h[0]+1)
        return sum(x*x for x in h)
