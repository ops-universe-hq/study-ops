import sys
sys.setrecursionlimit(500000)
read=sys.stdin.buffer.readline
n,m=map(int,read().split())
T=n+m+1
g=[[] for _ in range(T+1)]
def edge(u,v,c):
    a=[v,c,None]
    b=[u,0,a]
    a[2]=b
    g[u].append(a)
    g[v].append(b)
for i,x in enumerate(map(int,read().split()),1):
    if x: edge(0,i,x)
    edge(i,T,1)
for w in range(n+1,T):
    for u in list(map(int,read().split()))[1:]: edge(u,w,1)
    for u in list(map(int,read().split()))[1:]: edge(w,u,1)
def dfs(u):
    if u==T: return True
    while g[u] and idx[u]<len(g[u]):
        e=g[u][idx[u]]
        v=e[0]
        if e[1] and d[v]==d[u]+1 and dfs(v):
            e[1]-=1
            e[2][1]+=1
            return True
        idx[u]+=1
    return False
ans=0
while True:
    d=[-1]*(T+1)
    d[0]=0
    q=[0]
    for u in q:
        if u==T: break
        for v,c,_ in g[u]:
            if c and d[v]<0:
                d[v]=d[u]+1
                q.append(v)
    if d[T]<0: break
    idx=[0]*(T+1)
    while dfs(0): ans+=1
print(ans)
