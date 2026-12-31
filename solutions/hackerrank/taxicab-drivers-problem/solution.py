import sys
from bisect import bisect_right
read=sys.stdin.buffer.readline
n,H,V=map(int,read().split())
pos=[None]+[tuple(map(int,read().split())) for _ in range(n)]
g=[[] for _ in pos]
for _ in range(n-1):
    u,v=map(int,read().split())
    x,y=pos[u]
    a,b=pos[v]
    h=abs(x-a)
    t=abs(y-b)
    g[u].append((v,h,t))
    g[v].append((u,h,t))
def pairs(row):
    n=len(row)
    if n<2:return 0
    row.sort()
    if row[-1][0]*2<=H:
        ys=sorted(y for x,y in row)
        if 2*ys[-1]<=V:return n*(n-1)//2
        return sum(bisect_right(ys,V-y,0,i) for i,y in enumerate(ys))
    ys=sorted(y for x,y in row)
    if 2*ys[-1]<=V:
        j=n-1
        res=0
        for i,(x,y) in enumerate(row):
            while j>i and x+row[j][0]>H:j-=1
            if j<=i:break
            res+=j-i
        return res
    idx={y:i for i,y in enumerate(ys,1)}
    bit=[0]*(n+1)
    j=ans=0
    for x,y in reversed(row):
        while j<n and row[j][0]<=H-x:
            k=idx[row[j][1]]
            j+=1
            while k<=n:
                bit[k]+=1
                k+=k&-k
        k=bisect_right(ys,V-y)
        while k:
            ans+=bit[k]
            k&=k-1
        if 2*x<=H and 2*y<=V:ans-=1
    return ans//2
dead=[False]*(n+1)
p=[0]*(n+1)
sz=p.copy()
def solve(root):
    p[root]=0
    order=[root]
    for u in order:
        sz[u]=1
        for v,x,y in g[u]:
            if v!=p[u] and not dead[v]:
                p[v]=u
                order.append(v)
    half=len(order)//2
    for u in reversed(order):
        if sz[u]>half:break
        sz[p[u]]+=sz[u]
    dead[u]=True
    allpts=[]
    ans=0
    for v,x,y in g[u]:
        if dead[v]:continue
        if x<=H and y<=V:
            row=[]
            stack=[(v,u,x,y)]
            while stack:
                w,r,a,b=stack.pop()
                row.append((a,b))
                for z,h,t in g[w]:
                    if z!=r and not dead[z] and a+h<=H and b+t<=V:
                        stack.append((z,w,a+h,b+t))
            allpts.extend(row)
            ans-=pairs(row)
    ans+=len(allpts)+pairs(allpts)
    for v,x,y in g[u]:
        if not dead[v]:ans+=solve(v)
    return ans
print(n*(n-1)//2-solve(1))
