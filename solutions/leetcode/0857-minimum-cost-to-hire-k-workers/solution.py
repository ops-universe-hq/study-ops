class Solution:
    def mincostToHireWorkers(self, quality, wage, k):
        from heapq import heappush, heappop
        h = []
        total = 0
        best = float('inf')
        for ratio,q in sorted((w/q,q) for q,w in zip(quality,wage)):
            total += q
            heappush(h,-q)
            if len(h)>k:
                total += heappop(h)
            if len(h)==k:
                best = min(best,total*ratio)
        return best
