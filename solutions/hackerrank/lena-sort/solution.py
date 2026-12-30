import sys
read=sys.stdin.readline
def low(n):
    h=n.bit_length()
    return (h-1)*(n+1)-(1<<h)+2
def high(n): return n*(n-1)//2
for _ in range(int(read())):
    n,c=map(int,read().split())
    if not low(n)<=c<=high(n):
        print(-1)
        continue
    stack=[(1,n,c)]
    out=[]
    while stack:
        first,size,cost=stack.pop()
        if size<=1:
            if size: out.append(first)
            continue
        cost-=size-1
        l,r=0,(size-1)//2
        while l<r:
            mid=(l+r)//2
            if low(mid)+low(size-1-mid)<=cost: r=mid
            else: l=mid+1
        b=size-1-l
        left=min(high(l),cost-low(b))
        out.append(first+l)
        if b: stack.append((first+l+1,b,cost-left))
        if l: stack.append((first,l,left))
    print(*out)
