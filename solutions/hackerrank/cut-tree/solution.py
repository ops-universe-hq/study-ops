n,k=map(int,input().split())
g=[[] for _ in range(n+1)]
for _ in range(n-1):
    x,y=map(int,input().split())
    g[x].append(y)
    g[y].append(x)
ans=1
def visit(u,p):
    global ans
    d=[1]
    for v in g[u]:
        if v==p: continue
        child=visit(v,u)
        z=[0]*min(k+1,len(d)+len(child))
        for i,x in enumerate(d):
            if i<k: z[i+1]+=x
            for j,y in enumerate(child):
                if i+j>k: break
                z[i+j]+=x*y
        d=z
    ans+=sum(d[:k+1-int(p!=0)])
    return d
visit(1,0)
print(ans)
