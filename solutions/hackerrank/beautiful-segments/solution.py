import sys
from bisect import bisect_left
from array import array
data=iter(map(int,sys.stdin.buffer.read().split()))
n,q=next(data),next(data)
events={}
prev=[]
for i in range(1,n+1):
    x=next(data)
    cur=[]
    for v,end in prev:
        y=v&x
        if cur and cur[-1][0]==y:
            cur[-1]=(y,end)
        else:
            cur.append((y,end))
    if cur and cur[-1][0]==x:
        cur[-1]=(x,i)
    else:
        cur.append((x,i))
    for v,end in cur:
        if v not in events:events[v]=array('Q')
        events[v].append(i<<32|end)
    prev=cur
jobs=[]
for i in range(q):
    l,r,x=next(data),next(data),next(data)
    jobs.append((x,l,r,i))
def solve():
    bit=[0]*(n+1)
    f=bit.copy()
    ans=[0]*q
    keys=sorted(events,reverse=True)
    jobs.sort()
    for x,l,r,i in jobs:
        while keys and keys[-1]<=x:
            for code in events.pop(keys.pop()):
                j=code>>32
                y=code&4294967295
                delta=y-f[j]
                f[j]=y
                while j<=n:
                    bit[j]+=delta
                    j+=j&-j
        if f[r]<l:continue
        j=bisect_left(f,l,l,r+1)-1
        s=-(l-1)*(r-j)
        while r:
            s+=bit[r]
            r&=r-1
        while j:
            s-=bit[j]
            j&=j-1
        ans[i]=s
    print(*ans,sep='\n')
solve()
