class Solution:
    def earliestActivationTimes(self, n, edges, requiredSignals):
        from heapq import heappop, heappush
        adj = [[] for _ in range(n)]
        for u,v,d in edges:
            adj[u].append((v,d))
        ans = [-1]*n
        need = requiredSignals.copy()
        need[0] = 1
        heap = [(0,0)]
        while heap:
            time,u = heappop(heap)
            if ans[u]>=0:
                continue
            need[u] -= 1
            if not need[u]:
                ans[u] = time
                for v,d in adj[u]:
                    if ans[v]<0:
                        heappush(heap,(time+d,v))
        return ans
