import sys
read=sys.stdin.buffer.readline
n,m=map(int,read().split())
g=[[] for _ in range(n+1)]
for _ in range(n-1):
    u,v=map(int,read().split())
    g[u].append(v)
    g[v].append(u)
def bfs(s):
    d=[-1]*(n+1)
    d[s]=0
    q=[s]
    for u in q:
        for v in g[u]:
            if d[v]<0:
                d[v]=d[u]+1
                q.append(v)
    return q[-1],d
a,_=bfs(1)
b,x=bfs(a)
_,y=bfs(b)
for _ in range(m):
    u,k=map(int,read().split())
    print(max(x[u],y[u])+(k-1)*x[b])
