class Solution:
    def networkDelayTime(self, times, n, k):
        import heapq
        g=[[] for _ in range(n+1)]
        for u,v,w in times: g[u].append((v,w))
        q=[(0,k)]
        seen=set()
        while q:
            d,u=heapq.heappop(q)
            if u in seen: continue
            seen.add(u)
            if len(seen)==n: return d
            for v,w in g[u]:
                if v not in seen: heapq.heappush(q,(d+w,v))
        return -1
