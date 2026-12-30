class Solution:
    def palindromePath(self,n,edges,s,queries):
        g=[[] for _ in s]
        for x,y in edges:
            g[x].append(y)
            g[y].append(x)
        p=[0]*n
        tin=p[:]
        size=[1]*n
        order=[]
        stack=[0]
        while stack:
            u=stack.pop()
            order.append(u)
            tin[u]=len(order)
            for v in g[u]:
                if v!=p[u]:
                    p[v]=u
                    stack.append(v)
        for u in order[:0:-1]: size[p[u]]+=size[u]
        up=[p]
        for _ in range(n.bit_length()):
            a=up[-1]
            up.append([a[x] for x in a])
        def ancestor(u,v): return tin[u]<=tin[v]<tin[u]+size[u]
        def lca(u,v):
            if ancestor(u,v): return u
            for a in reversed(up):
                if not ancestor(a[u],v): u=a[u]
            return p[u]
        bit=[0]*(n+1)
        value=[0]*n
        def update(u,c):
            b=1<<(ord(c)-97)
            delta=b^value[u]
            value[u]=b
            for i in (tin[u],tin[u]+size[u]):
                while i<=n:
                    bit[i]^=delta
                    i+=i&-i
        def path(u):
            i=tin[u]
            x=0
            while i:
                x^=bit[i]
                i&=i-1
            return x
        for u,c in enumerate(s): update(u,c)
        ans=[]
        for q in queries:
            op,x,y=q.split()
            u=int(x)
            if op=='update': update(u,y)
            else:
                v=int(y)
                z=path(u)^path(v)^value[lca(u,v)]
                ans.append(z.bit_count()<=1)
        return ans
