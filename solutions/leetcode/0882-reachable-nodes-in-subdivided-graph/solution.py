class Solution:
    def reachableNodes(self, edges, maxMoves, n):
        from heapq import heappop,heappush
        adj = [[] for _ in range(n)]
        for a,b,w in edges:
            adj[a].append((b,w+1))
            adj[b].append((a,w+1))
        q = [(0,0)]
        rem = [-1]*n
        while q:
            d,i = heappop(q)
            if rem[i]>=0:
                continue
            rem[i] = maxMoves-d
            for j,w in adj[i]:
                if rem[j]<0 and d+w<=maxMoves:
                    heappush(q,(d+w,j))
        ans = sum(x>=0 for x in rem)
        for a,b,w in edges:
            ans += min(w,max(0,rem[a])+max(0,rem[b]))
        return ans
