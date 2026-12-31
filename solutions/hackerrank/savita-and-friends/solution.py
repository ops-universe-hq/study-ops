from heapq import heappop,heappush
import sys
read=sys.stdin.buffer.readline
def distances(s):
    d=[10**30]*(n+1)
    d[s]=0
    h=[(0,s)]
    while h:
        cost,u=heappop(h)
        if cost!=d[u]: continue
        for v,w in g[u]:
            z=cost+w
            if z<d[v]:
                d[v]=z
                heappush(h,(z,v))
    return d[1:]
for _ in range(int(read())):
    n,m,k=map(int,read().split())
    g=[[] for _ in range(n+1)]
    for i in range(1,m+1):
        u,v,w=map(int,read().split())
        if i==k: a,b,L=u,v,w
        g[u].append((v,w))
        g[v].append((u,w))
    pairs=sorted(zip(distances(a),distances(b)))
    best=(2*pairs[-1][0],0)
    y=0
    for i in range(n-1,-1,-1):
        y=max(y,pairs[i][1])
        x=pairs[i-1][0] if i else -10**30
        t=max(0,min(2*L,L+y-x))
        best=min(best,(max(2*x+t,2*y+2*L-t),t))
    print('%.5f %.5f'%(best[1]/2,best[0]/2))
