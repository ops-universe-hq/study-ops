import sys
n,*a=map(int,sys.stdin.buffer.read().split())
def intervals(s):
    return s*(s+1)//2
def pairs(s):
    return (s-1)*s*(s+1)*(s+2)//24
size=[0]*(n+2)
ans=total=0
for i in sorted(range(n),key=a.__getitem__,reverse=True):
    l=size[i]
    r=size[i+2]
    s=l+r+1
    size[i+1-l]=size[i+1+r]=s
    x,y=intervals(l),intervals(r)
    delta=(l+1)*(r+1)
    extra=pairs(s)-pairs(l)-pairs(r)-x*y+delta*(total-x-y)
    ans+=extra*a[i]
    total+=delta
print(ans%1000000007)
