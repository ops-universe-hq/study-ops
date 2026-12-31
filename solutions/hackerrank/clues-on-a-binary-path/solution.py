n,m,d=map(int,input().split())
g=[[] for _ in range(n)]
for _ in range(m):
    u,v,c=map(int,input().split())
    g[u-1].append((v-1,c))
    g[v-1].append((u-1,c))
def expand(state,k):
    for j in range(k):
        shift=1<<j
        nxt=[]
        for adj in g:
            a=b=0
            for v,c in adj:
                if c: b|=state[v]
                else: a|=state[v]
            nxt.append(a|(b<<shift))
        state=nxt
    return state
k=d//2
left=expand([1]+[0]*(n-1),k)
right=expand([1]*n,d-k)
ans=0
for i in range(1<<k):
    mask=0
    for j,x in enumerate(left):
        if x>>i&1: mask|=right[j]
    ans+=bin(mask).count('1')
print(ans)
