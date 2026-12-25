class Solution:
    def maxPerformance(self, n, speed, efficiency, k):
        from heapq import heappush,heappop
        heap = []
        total = best = 0
        for e,s in sorted(zip(efficiency,speed),reverse=True):
            heappush(heap,s)
            total += s
            if len(heap)>k:
                total -= heappop(heap)
            best = max(best,total*e)
        return best%1000000007
