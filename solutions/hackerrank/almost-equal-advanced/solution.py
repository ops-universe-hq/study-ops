import sys
from bisect import bisect_left,bisect_right
def solve():
    read=sys.stdin.buffer.readline
    n,k=map(int,read().split())
    h=list(map(int,read().split()))
    xs=sorted(set(h))
    ids={x:i for i,x in enumerate(xs)}
    a=[ids[x] for x in h]
    low=[bisect_left(xs,x-k) for x in xs]
    high=[bisect_right(xs,x+k) for x in xs]
    q=int(read())
    B=max(1,int(1.22*n/q**0.5))
    queries=[]
    for i in range(q):
        l,r=map(int,read().split())
        b=l//B
        queries.append((b,r+1 if b%2==0 else -r-1,l,i))
    queries.sort()
    jobs=[[] for _ in range(n+1)]
    l=r=0
    for _,y,x,i in queries:
        y=abs(y)
        if l<x:jobs[r].append((l,x,i,1))
        if l>x:jobs[r].append((x,l,i,-1))
        if r<y:jobs[x].append((r,y,i,1))
        if r>y:jobs[x].append((y,r,i,-1))
        l,r=x,y
    delta=[0]*q
    pref=[0]*(n+1)
    extra=[0]*((n>>8)+2)
    counts=[0]*(n+1)
    for t in range(1,n+1):
        u=a[t-1]
        pref[t]=pref[t-1]+counts[u]+extra[u>>8]
        l=low[u]
        r=high[u]
        i=(l+255)>>8
        j=r>>8
        if i>=j:
            for v in range(l,r):counts[v]+=1
        else:
            for v in range(l,i<<8):counts[v]+=1
            for v in range(i,j):extra[v]+=1
            for v in range(j<<8,r):counts[v]+=1
        for lo,hi,idx,sign in jobs[t]:
            s=0
            for v in range(lo,hi):
                w=a[v]
                s+=counts[w]+extra[w>>8]
            delta[idx]+=sign*s
    c=0
    out=[0]*q
    for _,y,x,i in queries:
        c+=delta[i]
        out[i]=pref[x]+pref[abs(y)]+x-c
    print(*out,sep='\n')
solve()
