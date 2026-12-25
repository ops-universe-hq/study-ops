class Solution:
    def minimumWeight(self, n, edges, src1, src2, dest):
        import heapq
        g=[[] for _ in range(n)]
        r=[[] for _ in range(n)]
        for a,b,w in edges:
            g[a].append((b,w))
            r[b].append((a,w))
        inf=10**20
        def dist(graph,x):
            d=[inf]*n
            d[x]=0
            q=[(0,x)]
            while q:
                cost,u=heapq.heappop(q)
                if cost!=d[u]: continue
                for v,w in graph[u]:
                    if cost+w<d[v]:
                        d[v]=cost+w
                        heapq.heappush(q,(d[v],v))
            return d
        ans=min(map(sum,zip(dist(g,src1),dist(g,src2),dist(r,dest))))
        return ans if ans<inf else -1
