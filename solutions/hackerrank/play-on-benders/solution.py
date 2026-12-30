import sys
read=sys.stdin.buffer.readline
n,m=map(int,read().split())
adj=[[] for _ in range(n+1)]
deg=[0]*(n+1)
for _ in range(m):
    u,v=map(int,read().split())
    adj[u].append(v)
    deg[v]+=1
q=[i for i in range(1,n+1) if deg[i]==0]
for u in q:
    for v in adj[u]:
        deg[v]-=1
        if deg[v]==0: q.append(v)
g=[0]*(n+1)
for u in reversed(q):
    seen={g[v] for v in adj[u]}
    while g[u] in seen: g[u]+=1
out=[]
for _ in range(int(read())):
    read()
    x=0
    for v in map(int,read().split()): x^=g[v]
    out.append('Bumi' if x else 'Iroh')
print(*out,sep='\n')
