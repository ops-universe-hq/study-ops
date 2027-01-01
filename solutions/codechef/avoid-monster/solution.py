import sys
input=sys.stdin.buffer.readline
def solve():
    n,q=map(int,input().split())
    g=[[] for _ in range(n+1)]
    for _ in range(n-1):
        a,b=map(int,input().split())
        g[a].append(b)
        g[b].append(a)
    par=[0]*(n+1)
    dep=[0]*(n+1)
    branch=[0]*(n+1)
    size=[1]*(n+1)
    order=[1]
    for u in order:
        branch[u]=u if len(g[u])>=3 else branch[par[u]]
        for v in g[u]:
            if v!=par[u]:
                par[v]=u
                dep[v]=dep[u]+1
                order.append(v)
    for v in reversed(order):size[par[v]]+=size[v]
    up=[par]
    for _ in range(n.bit_length()):
        p=up[-1]
        up.append([p[i] for i in p])
    def lift(v,d):
        while d:
            v=up[(d&-d).bit_length()-1][v]
            d&=d-1
        return v
    def lca(x,y):
        if dep[x]<dep[y]:x,y=y,x
        x=lift(x,dep[x]-dep[y])
        if x==y:return x
        for p in reversed(up):
            if p[x]!=p[y]:x,y=p[x],p[y]
        return par[x]
    out=[]
    for _ in range(q):
        a,b=map(int,input().split())
        c=lca(a,b)
        d=dep[a]+dep[b]-2*dep[c]
        left=size[a]-1 if c!=a else n-size[lift(b,d-1)]-1
        right=n-d-1-left
        if c==b:right=n-size[lift(a,d-1)]-1
        else:right=size[b]-1
        if left+right+d+1==n:
            ans=left*(left+d-1)
            if right:ans+=(right+d)*(right+d-1)
            else:ans+=d*(d-1)-d*d//4
        elif right:
            ans=(n-1)**2
        else:
            v=branch[par[b]]
            if b!=c and v and dep[v]>=dep[c]:
                last=d-dep[b]+dep[v]
            else:
                v=a
                for p in reversed(up):
                    z=p[v]
                    if z and dep[z]>dep[c] and branch[z]:
                        if dep[branch[z]]>dep[c]:v=z
                last=dep[a]-dep[branch[v]]
            m=min(d,2*last-1)
            ans=(n-1)**2-(d-m)*(n-d)-d*d//4+m*m//4
        out.append(ans)
    print(*out,sep='\n')
for _ in range(int(input())):solve()
