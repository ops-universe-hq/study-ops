import sys
from functools import lru_cache
it=iter(map(int,sys.stdin.buffer.read().split()))
m,n=next(it),next(it)
h=[[next(it) for j in range(n-1)]+[0] for i in range(m)]
v=[[next(it) for j in range(n)] for i in range(m-1)]+[[0]*n]
@lru_cache(None)
def step(state,j):
    a,b=state[j:j+2]
    t=list(state)
    t[j]=t[j+1]=0
    def canon():
        ids={0:0}
        return tuple(ids.setdefault(x,len(ids)) for x in t)
    if a and b:
        if a==b: return []
        t[t.index(b)]=a
        return [(canon(),0,0)]
    if a or b:
        t[j]=a or b
        down=canon()
        t[j],t[j+1]=0,a or b
        return [(down,1,0),(canon(),0,1)]
    t[j]=t[j+1]=99
    return [(canon(),1,1)]
dp={(0,)*(n+1):0}
ans=10**15
for i in range(m):
    for j in range(n):
        nxt={}
        for s,c in dp.items():
            if i==m-1 and j==n-1:
                if s[j] and s[j]==s[j+1] and not any(s[:j]): ans=min(ans,c)
                continue
            for t,d,r in step(s,j):
                if d and i==m-1 or r and j==n-1: continue
                z=c+d*v[i][j]+r*h[i][j]
                if z<nxt.get(t,10**15): nxt[t]=z
        dp=nxt
    dp={(0,)+s[:-1]:c for s,c in dp.items()}
print(ans if ans<10**15 else 0)
