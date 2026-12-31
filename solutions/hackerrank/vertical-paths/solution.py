import sys
from collections import deque
read=sys.stdin.buffer.readline
def solve():
    n,m=map(int,read().split())
    g=[[] for _ in range(n+1)]
    def edge(a,b,c,w):
        x=[b,c,w,None]
        y=[a,0,-w,x]
        x[3]=y
        g[a].append(x)
        g[b].append(y)
        return x
    tree=[[] for _ in g]
    for _ in range(n-1):
        u,v,c=map(int,read().split())
        tree[u].append((v,c))
        tree[v].append((u,c))
    par=[0]*(n+1)
    order=[1]
    for u in order:
        for v,c in tree[u]:
            if v!=par[u]:
                par[v]=u
                order.append(v)
                edge(u,v,c,0)
    paths=[]
    scale=n+1
    eps=1
    for _ in range(m):
        u,v,w=map(int,read().split())
        if w<=0: continue
        paths.append((edge(v,u,1,-w*scale),w))
        eps=max(eps,w*scale)
    p=[0]*(n+1)
    ex=p.copy()
    while eps>1:
        eps=max(1,eps//8)
        for u in order:
            for e in g[u]:
                v,c,w,r=e
                if c and p[u]+w<p[v]:
                    ex[u]-=c
                    ex[v]+=c
                    e[1]=0
                    r[1]+=c
        q=deque(u for u in order if ex[u]>0)
        while q:
            u=q.popleft()
            while ex[u]>0:
                high=-10**50
                for e in g[u]:
                    v,c,w,r=e
                    if not c: continue
                    z=p[v]-w
                    if z>p[u]:
                        f=min(c,ex[u])
                        if ex[v]<=0<ex[v]+f: q.append(v)
                        ex[v]+=f
                        ex[u]-=f
                        e[1]-=f
                        r[1]+=f
                        if not ex[u]: break
                    elif z>high: high=z
                if ex[u]: p[u]=high-eps
    print(sum(w for e,w in paths if not e[1]))
for _ in range(int(read())): solve()
