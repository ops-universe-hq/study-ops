class Solution:
    def minimumWeight(self,edges,queries):
        n = len(edges)+1
        graph = [[] for _ in range(n)]
        for u,v,w in edges:
            graph[u].append((v,w))
            graph[v].append((u,w))
        d,p,h = [0]*n,[0]*n,[0]*n
        q = [0]
        for u in q:
            for v,w in graph[u]:
                if v==p[u]: continue
                p[v]=u
                h[v]=h[u]+1
                d[v]=d[u]+w
                q.append(v)
        up = [p]
        for _ in range(n.bit_length()):
            a = up[-1]
            up.append([a[i] for i in a])
        def lca(u,v):
            if h[u]<h[v]: u,v=v,u
            delta = h[u]-h[v]
            for j in range(delta.bit_length()):
                if delta>>j&1: u=up[j][u]
            if u==v: return u
            for a in reversed(up):
                if a[u]!=a[v]: u,v=a[u],a[v]
            return p[u]
        ans = []
        for x,y,z in queries:
            ans.append(d[x]+d[y]+d[z]-d[lca(x,y)]-d[lca(y,z)]-d[lca(x,z)])
        return ans
