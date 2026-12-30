import sys
sys.setrecursionlimit(500000)
N=31624
s=bytearray([1])*N
pr=[]
for i in range(2,N):
    if s[i]:
        pr.append(i)
        for j in range(i*i,N,i): s[j]=0
def factors(x):
    for p in pr:
        if p*p>x: break
        if x%p==0:
            yield p
            x//=p
            while x%p==0: x//=p
            if x<N and s[x] and x>1: break
    if x>1: yield x
n=int(input())
a=list(map(int,input().split()))
b=list(map(int,input().split()))
adj={}
for i,x in enumerate(b):
    for p in factors(x): adj.setdefault(p,[]).append(i)
g=[[p for p in factors(x) if p in adj] for x in a]
mate=[-1]*n
free=[i for i in range(n) if g[i]]
def dfs(u):
    for p in g[u]:
        if level.get(p)!=dist[u]: continue
        row=adj[p]
        while ptr[p]:
            ptr[p]-=1
            j=row[ptr[p]]
            v=mate[j]
            if v<0 or (dist[v]==dist[u]+1 and dfs(v)):
                mate[j]=u
                return True
    dist[u]=-1
    return False
ans=0
while free:
    dist=[-1]*n
    level={}
    queue=free.copy()
    for u in free: dist[u]=0
    limit=n+1
    for u in queue:
        if dist[u]>limit: break
        for p in g[u]:
            if p in level: continue
            level[p]=dist[u]
            for j in adj[p]:
                v=mate[j]
                if v<0: limit=dist[u]
                elif dist[v]<0:
                    dist[v]=dist[u]+1
                    queue.append(v)
    if limit>n: break
    ptr={p:len(adj[p]) for p in level}
    rem=[u for u in free if not dfs(u)]
    ans+=len(free)-len(rem)
    free=rem
print(ans)
