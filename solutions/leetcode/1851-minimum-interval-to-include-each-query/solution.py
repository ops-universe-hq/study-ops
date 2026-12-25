class Solution:
    def minInterval(self, intervals, queries):
        from heapq import heappush,heappop
        intervals.sort(reverse=True)
        q = []
        ans = {}
        for x in sorted(queries):
            while intervals and intervals[-1][0]<=x:
                a,b = intervals.pop()
                heappush(q,(b-a+1,b))
            while q and q[0][1]<x:
                heappop(q)
            ans[x] = q[0][0] if q else -1
        return [ans[x] for x in queries]
