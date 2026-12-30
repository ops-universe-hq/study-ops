class Solution:
    def kthSmallest(self,par,vals,queries):
        from sortedcontainers import SortedSet
        g=[[] for _ in par]
        for i in range(1,len(par)): g[par[i]].append(i)
        narvetholi=(par,vals,queries)
        ask=defaultdict(list)
        for i,(u,k) in enumerate(queries): ask[u].append((i,k))
        x=vals[:]
        order=[0]
        for u in order:
            for v in g[u]:
                x[v]^=x[u]
                order.append(v)
        ans=[-1]*len(queries)
        bags={}
        for u in reversed(order):
            a=None
            for v in g[u]:
                b=bags.pop(v)
                if a is None:
                    a=b
                    continue
                if len(a)<len(b): a,b=b,a
                for z in b: a.add(z)
            if a is None: a=SortedSet()
            a.add(x[u])
            bags[u]=a
            for i,k in ask[u]:
                if k<=len(a): ans[i]=a[k-1]
        return ans
