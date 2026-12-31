import sys,random
read=sys.stdin.buffer.readline
def solve(n):
    g=[[] for _ in range(n+1)]
    labels={}
    for _ in range(n-1):
        u,v,w=map(int,read().split())
        if w not in labels:
            labels[w]=random.getrandbits(128)
        x=labels[w]
        g[u].append((v,x))
        g[v].append((u,x))
    del labels
    freq={}
    stack=[(1,0,0)]
    ans=n*(n-1)//2
    while stack:
        u,p,h=stack.pop()
        t=freq.get(h,0)
        ans-=t
        freq[h]=t+1
        for v,x in g[u]:
            if v!=p:stack.append((v,u,h^x))
        g[u]=None
    print(ans)
for _ in range(int(read())):
    solve(int(read()))
