class Solution:
    def assignEdgeWeights(self,edges,queries):
        n=len(edges)+2
        g=[[] for _ in range(n)]
        for x,y in edges:
            g[x].append(y)
            g[y].append(x)
        p=[0]*n
        d=[0]*n
        q=[1]
        for u in q:
            for v in g[u]:
                if v!=p[u]:
                    p[v]=u
                    d[v]=d[u]+1
                    q.append(v)
        up=[p]
        for _ in range(n.bit_length()):
            a=up[-1]
            up.append([a[i] for i in a])
        ans=[]
        for u,v in queries:
            if u==v:
                ans.append(0)
                continue
            h=d[u]+d[v]
            if d[u]<d[v]: u,v=v,u
            diff=d[u]-d[v]
            for j in range(diff.bit_length()):
                if diff>>j&1: u=up[j][u]
            if u!=v:
                for a in reversed(up):
                    if a[u]!=a[v]: u,v=a[u],a[v]
                u=p[u]
            ans.append(pow(2,h-2*d[u]-1,1000000007))
        return ans
