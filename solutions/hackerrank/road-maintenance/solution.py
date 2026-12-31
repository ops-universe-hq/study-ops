import sys
read=sys.stdin.buffer.readline
P=1000000007
n,m=map(int,read().split())
g=[[] for _ in range(n+1)]
for _ in range(n-1):
    a,b=map(int,read().split())
    g[a].append(b)
    g[b].append(a)
order=[1]
par=[0]*(n+1)
for u in order:
    for v in g[u]:
        if v!=par[u]:
            par[v]=u
            order.append(v)
match=[[] for _ in range(2*m+1)]
for r in range(2*m+1):
    z=1
    for j in range(r//2+1):
        h=r-2*j
        match[r].append((r-j,z,h))
        z=z*h*(h-1)//(2*j+2)
def solve():
    dp=[None]*(n+1)
    leaf=[(0,0,1),(0,1,1)]
    for u in reversed(order):
        if u!=1 and len(g[u])==1:
            dp[u]=leaf
            continue
        states=None
        for v in g[u]:
            if v==par[u]: continue
            if states is None:
                states=dp[v]
                continue
            out={}
            for p,r,x in states:
                for q,t,y in dp[v]:
                    a,b=p+q,r+t
                    if 2*a+b<=2*m:
                        out[a,b]=(out.get((a,b),0)+x*y)%P
            states=[(a,b,z) for (a,b),z in out.items()]
        closed=[0]*(m+1)
        opened=[0]*m
        for p,r,x in states or [(0,0,1)]:
            for k,z,h in match[r]:
                j=p+k
                if j<=m:
                    closed[j]+=x*z
                    if j<m: opened[j]+=x*z
                    if h: opened[j-1]+=x*z*h
        dp[u]=[(i,0,x%P) for i,x in enumerate(closed) if x]+[(i,1,x%P) for i,x in enumerate(opened) if x]
    print(closed[m]%P)
solve()
