class Solution:
    def findAnswer(self, n, edges):
        from heapq import heappush,heappop
        g = [[] for _ in range(n)]
        for x,y,w in edges:
            g[x].append((y,w))
            g[y].append((x,w))
        def dist(s):
            d = [float('inf')]*n
            d[s] = 0
            q = [(0,s)]
            while q:
                t,x = heappop(q)
                if d[x]!=t:
                    continue
                for y,w in g[x]:
                    if t+w<d[y]:
                        d[y] = t+w
                        heappush(q,(d[y],y))
            return d
        a,b = dist(0),dist(n-1)
        if a[-1]==float('inf'):
            return [False]*len(edges)
        return [min(a[x]+b[y],a[y]+b[x])+w==a[-1] for x,y,w in edges]
