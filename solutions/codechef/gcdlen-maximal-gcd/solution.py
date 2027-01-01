import sys
from math import gcd
input=sys.stdin.buffer.readline

def extend(a,b):
    x,n=a[-1]
    if x==1:
        return a[:-1]+[(1,n+b[-1][1])]
    c=a.copy()
    for y,l in b:
        z=gcd(x,y)
        if z==x:
            c[-1]=(x,n+l)
        else:
            c.append((z,n+l))
            x=z
    return c

def merge(a,b):
    pa,sa,x=a
    pb,sb,y=b
    best=max(x,y)
    bound=sa[-1][1]+pb[-1][1]
    for g,i in sa:
        if g*bound<=best:break
        for h,j in pb:
            if h*bound<=best:break
            v=gcd(g,h)*(i+j)
            if v>best:best=v
    return extend(pa,pb),extend(sb,sa),best

def progression(x,y,n):
    if n==1 or not y:
        p=[(x,n)]
        return p,p,x*n
    g=gcd(x,y)
    z=x+(n-1)*y
    p=[(x,1),(g,n)] if x!=g else [(g,n)]
    return p,[(z,1),(g,n)],max(z,g*n)

def solve():
    n,q=map(int,input().split())
    a=list(map(int,input().split()))
    def build(l,r):
        if l==r:return (progression(a[l],0,1),None,None,a[l],0)
        m=(l+r)//2
        left=build(l,m)
        right=build(m+1,r)
        return (merge(left[0],right[0]),left,right,0,0)
    def update(node,l,r):
        if L<=l and r<=R:
            z=x+y*(l-L)
            return (progression(z,y,r-l+1),None,None,z,y)
        m=(l+r)//2
        _,left,right,u,v=node
        if left is None:
            left=(progression(u,v,m-l+1),None,None,u,v)
            u+=v*(m-l+1)
            right=(progression(u,v,r-m),None,None,u,v)
        if L<=m:left=update(left,l,m)
        if R>m:right=update(right,m+1,r)
        return (merge(left[0],right[0]),left,right,0,0)
    root=build(0,n-1)
    out=[root[0][2]]
    for _ in range(q):
        L,R,x,y=map(int,input().split())
        L-=1
        R-=1
        root=update(root,0,n-1)
        out.append(root[0][2])
    print(*out,sep='\n')
for _ in range(int(input())):
    solve()
