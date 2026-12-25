class Solution:
    def minCost(self, maxTime, edges, passingFees):
        from heapq import heappop,heappush
        n = len(passingFees)
        adj = [[] for _ in range(n)]
        for a,b,t in edges:
            adj[a].append((b,t))
            adj[b].append((a,t))
        best = [maxTime+1]*n
        q = [(passingFees[0],0,0)]
        while q:
            cost,t,i = heappop(q)
            if t>=best[i]:
                continue
            if i==n-1:
                return cost
            best[i] = t
            for j,d in adj[i]:
                if t+d<best[j]:
                    heappush(q,(cost+passingFees[j],t+d,j))
        return -1
