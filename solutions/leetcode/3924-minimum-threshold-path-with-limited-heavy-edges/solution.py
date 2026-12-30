class Solution:
    def minimumThreshold(self,n,edges,source,target,k):
        g=[[] for _ in range(n)]
        for u,v,w in edges:
            g[u].append((v,w))
            g[v].append((u,w))
        def ok(t):
            q=deque([source])
            d=[k+1]*n
            d[source]=0
            while q:
                u=q.popleft()
                if u==target: return True
                for v,w in g[u]:
                    cost=d[u]+(w>t)
                    if cost<d[v]:
                        d[v]=cost
                        if w>t: q.append(v)
                        else: q.appendleft(v)
            return False
        a=sorted({0}|{w for u,v,w in edges})
        j=bisect_left(a,True,key=ok)
        return a[j] if j<len(a) else -1
