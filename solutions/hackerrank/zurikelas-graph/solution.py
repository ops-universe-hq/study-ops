import sys
read=sys.stdin.buffer.readline
q=int(read())
g=[[] for _ in range(q+1)]
take=[0]*(q+1)
skip=take.copy()
seen=bytearray(q+1)
def collapse(x):
    if seen[x]: return 0
    order=[(x,0)]
    seen[x]=1
    for u,p in order:
        for v in g[u]:
            if not seen[v]:
                seen[v]=1
                order.append((v,u))
    for u,p in reversed(order):
        take[p]+=skip[u]
        skip[p]+=max(take[u],skip[u])
    return max(take[x],skip[x])
k=0
for _ in range(q):
    op,*args=read().split()
    x=int(args[0])
    if op==b'B':
        y=int(args[1])
        g[x].append(y)
        g[y].append(x)
    else:
        k+=1
        take[k]=x if op==b'A' else collapse(x)
print(sum(collapse(i) for i in range(1,k+1)))
