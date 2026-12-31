import sys
from itertools import accumulate
n,*a=map(int,sys.stdin.buffer.read().split())
def solve():
    coords=sorted(set(accumulate(a)))
    idx={x:i for i,x in enumerate(coords)}
    N=len(coords)
    tree=[None]*(4*N)
    tree[1]=(0,0)
    x=q=ans=0
    for z in a:
        x+=z
        q+=z*z
        k=idx[x]
        l=0
        r=N-1
        i=1
        best=0
        while tree[i]:
            u,v=tree[i]
            w=u*x+v
            if w>best:best=w
            if l==r:break
            mid=(l+r)//2
            if k<=mid:
                r=mid
                i*=2
            else:
                l=mid+1
                i=2*i+1
        value=x*x-q+best
        if value>ans:ans=value
        u,v=-2*x,x*x+q
        l=0
        r=N-1
        i=1
        while True:
            if tree[i] is None:
                tree[i]=(u,v)
                break
            b,c=tree[i]
            mid=(l+r)//2
            if (u-b)*coords[mid]+v>c:
                tree[i]=(u,v)
                u,v,b,c=b,c,u,v
            if u<b:
                if (u-b)*coords[l]+v<=c:break
                i*=2
                r=mid
            else:
                if (u-b)*coords[r]+v<=c:break
                i=2*i+1
                l=mid+1
    print(ans//2)
solve()
