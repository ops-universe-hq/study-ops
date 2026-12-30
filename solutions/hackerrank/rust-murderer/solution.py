import sys
read=sys.stdin.readline
for _ in range(int(read())):
    n,m=map(int,read().split())
    g=[set() for _ in range(n+1)]
    for _ in range(m):
        a,b=map(int,read().split())
        g[a].add(b)
        g[b].add(a)
    s=int(read())
    unseen=set(range(1,n+1))
    unseen.remove(s)
    d=[-1]*(n+1)
    d[s]=0
    q=[s]
    for u in q:
        if not unseen: break
        for v in unseen-g[u]:
            d[v]=d[u]+1
            q.append(v)
        unseen.intersection_update(g[u])
    print(*(d[1:s]+d[s+1:]))
