class Solution:
    def findMedian(self,n,edges,queries):
        g=[[] for _ in range(n)]
        for u,v,w in edges:
            g[u].append((v,w))
            g[v].append((u,w))
        p,h,d=[0]*n,[0]*n,[0]*n
        q=[0]
        for u in q:
            for v,w in g[u]:
                if v!=p[u]:
                    p[v]=u
                    d[v]=d[u]+w
                    h[v]=h[u]+1
                    q.append(v)
        up=[p]
        for _ in range(n.bit_length()):
            a=up[-1]
            up.append([a[z] for z in a])
        def lca(u,v):
            if h[u]<h[v]: u,v=v,u
            diff=h[u]-h[v]
            for j in range(diff.bit_length()):
                if diff>>j&1: u=up[j][u]
            if u==v: return u
            for a in reversed(up):
                if a[u]!=a[v]: u,v=a[u],a[v]
            return p[u]
        ans=[]
        for u,v in queries:
            length=d[u]+d[v]-2*d[lca(u,v)]
            if u==v: ans.append(u)
            elif d[u]>=d[v]:
                x=u
                for a in reversed(up):
                    if 2*(d[u]-d[a[x]])<length: x=a[x]
                ans.append(p[x])
            else:
                x=v
                for a in reversed(up):
                    if 2*(d[v]-d[a[x]])<=length: x=a[x]
                ans.append(x)
        return ans
