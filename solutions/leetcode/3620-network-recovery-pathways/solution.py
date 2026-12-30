class Solution:
    def findMaxPathScore(self,edges,online,k):
        n=len(online)
        g=[[] for _ in online]
        deg=[0]*n
        for u,v,w in edges:
            if online[u] and online[v]:
                g[u].append((v,w))
                deg[v]+=1
        order=[i for i in range(n) if not deg[i]]
        for u in order:
            for v,w in g[u]:
                deg[v]-=1
                if not deg[v]: order.append(v)
        def ok(t):
            d=[k+1]*n
            d[0]=0
            for u in order:
                if d[u]>k: continue
                for v,w in g[u]:
                    if w>=t and d[u]+w<d[v]: d[v]=d[u]+w
            return d[-1]<=k
        costs=sorted(set(w for u,v,w in edges))
        lo,hi=-1,len(costs)
        while hi-lo>1:
            mid=(lo+hi)//2
            if ok(costs[mid]): lo=mid
            else: hi=mid
        return costs[lo] if lo>=0 else -1
