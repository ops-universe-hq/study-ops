from heapq import heapify,heappop,heappush
n,k=map(int,input().split())
b=[input() for _ in range(n)]
g=[]
left=[]
right=[]
col=[0]*n
for i,row in enumerate(b):
    for j,c in enumerate(row):
        if c=='#': continue
        if j==0 or row[j-1]=='#':
            u=len(g)
            left.append(u)
            g.append(set())
        if i==0 or b[i-1][j]=='#':
            col[j]=len(g)
            right.append(col[j])
            g.append(set())
        g[u].add(col[j])
d=[0]*len(g)
ans=0
for _ in range(k):
    p=[-2]*len(g)
    h=[(d[u],u) for u in left if g[u]]
    heapify(h)
    best=10**9
    while h:
        cost,u=heappop(h)
        if cost>=best: break
        if p[u]!=-2: continue
        p[u]=-1
        q=[u]
        for a in q:
            for v in g[a]:
                if p[v]!=-2: continue
                p[v]=a
                if cost+d[v]<best:
                    best=cost+d[v]
                    end=v
                for w in g[v]:
                    if p[w]==-2:
                        p[w]=v
                        q.append(w)
            if best==cost: break
    ans+=best
    d[end]+=1
    while p[end]!=-1:
        a=p[end]
        g[a].remove(end)
        g[end].add(a)
        end=a
    d[end]+=1
print(ans)
