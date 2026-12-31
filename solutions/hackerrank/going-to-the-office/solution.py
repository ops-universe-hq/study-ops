import sys
from heapq import heappop,heappush
read=sys.stdin.buffer.readline
n,m=map(int,read().split())
g=[[] for _ in range(n)]
for _ in range(m):
    u,v,w=map(int,read().split())
    g[u].append((v,w))
    g[v].append((u,w))
s,t=map(int,read().split())
inf=10**30
def dij(s):
    d=[inf]*n
    p=[-1]*n
    d[s]=0
    h=[(0,s)]
    order=[]
    while h:
        z,u=heappop(h)
        if d[u]!=z: continue
        order.append(u)
        for v,w in g[u]:
            if z+w<d[v]:
                d[v]=z+w
                p[v]=u
                heappush(h,(z+w,v))
    return d,p,order
a,p,o=dij(s)
b,r,f=dij(t)
path=[]
x=t
while x!=-1:
    path.append(x)
    x=p[x]
path.reverse()
pos={u:i for i,u in enumerate(path)}
def labels(order,par):
    d=[-1]*n
    for u in order: d[u]=pos.get(u,d[par[u]])
    return d
l=labels(o,p)
y=labels(f,r)
events=[[] for _ in path]
for u in o:
    for v,w in g[u]:
        if l[u]<y[v] and not (u in pos and v in pos and pos[v]==pos[u]+1):
            events[l[u]].append((a[u]+w+b[v],y[v]))
h=[]
ans={}
for i in range(len(path)-1):
    for e in events[i]: heappush(h,e)
    while h and h[0][1]<=i: heappop(h)
    u,v=path[i:i+2]
    ans[u,v]=ans[v,u]=h[0][0] if h else inf
for _ in range(int(read())):
    u,v=map(int,read().split())
    z=ans.get((u,v),a[t])
    print(z if z<inf else 'Infinity')
