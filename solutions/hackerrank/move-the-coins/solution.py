import sys
it=iter(map(int,sys.stdin.buffer.read().split()))
n=next(it)
coins=[0]+[next(it) for _ in range(n)]
g=[[] for _ in coins]
for _ in range(n-1):
    u,v=next(it),next(it)
    g[u].append(v)
    g[v].append(u)
order=[]
p=[0]*(n+1)
tin=p.copy()
odd=p.copy()
size=[1]*(n+1)
stack=[1]
nim=0
while stack:
    u=stack.pop()
    tin[u]=len(order)
    order.append(u)
    if odd[u]: nim^=coins[u]
    for v in g[u]:
        if p[u]!=v:
            p[v]=u
            odd[v]=odd[u]^1
            stack.append(v)
for u in reversed(order):
    size[p[u]]+=size[u]
    coins[p[u]]^=coins[u]
ans=[]
for _ in range(next(it)):
    u,v=next(it),next(it)
    if tin[u]<=tin[v]<tin[u]+size[u]:
        ans.append('INVALID')
    else:
        z=nim^coins[u] if odd[u]==odd[v] else nim
        ans.append('YES' if z else 'NO')
print('\n'.join(ans))
