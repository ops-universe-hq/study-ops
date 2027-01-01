import sys
from math import factorial
input=sys.stdin.buffer.readline
n,m,x=map(int,input().split())
a=[list(map(int,input().split())) for _ in range(n)]
keys=sorted(set(v for row in a for v in row))
idx={v:i+1 for i,v in enumerate(keys)}
s=len(keys)+2
mate=[0]+[idx.get(v^x,0) for v in keys]+[0]
for row in a:
    for i,v in enumerate(row):row[i]=idx[v]
del idx,keys
mx=[0]*s
mn=[0]*s
lp=[0]*s
hp=[0]*s
def count(low,high):
    h=s-1
    l=0
    total=cur=0
    for j in range(m):
        u=high[j]
        v=low[j]
        while h<=u:
            z=mate[h]
            if mn[z]:
                r=min(mx[h],mn[z])
                left=max(mx[hp[h]],mn[lp[z]])
                if r>left:cur-=r-left
            mx[h]=0
            h=hp[h]
        while l>=v:
            z=mate[l]
            if mx[z]:
                r=min(mn[l],mx[z])
                left=max(mn[lp[l]],mx[hp[z]])
                if r>left:cur-=r-left
            mn[l]=0
            l=lp[l]
        z=mate[u]
        if mn[z]:
            left=max(mx[h],mn[lp[z]])
            if mn[z]>left:cur+=mn[z]-left
        mx[u]=j+1
        hp[u]=h
        h=u
        z=mate[v]
        if mx[z]:
            left=max(mn[l],mx[hp[z]])
            if mx[z]>left:cur+=mx[z]-left
        mn[v]=j+1
        lp[v]=l
        l=v
        total+=cur
    while l:
        mn[l]=0
        l=lp[l]
    while h!=s-1:
        mx[h]=0
        h=hp[h]
    return total
def dfs(start,depth,lo,hi):
    res=0
    for i in range(start,n):
        row=a[i]
        if depth:
            low=[min(y,z) for y,z in zip(lo,row)]
            high=[max(y,z) for y,z in zip(hi,row)]
        else:
            low=high=row
        res+=count(low,high)*factorial(depth+1)*factorial(n-depth)
        if i+1<n:res+=dfs(i+1,depth+1,low,high)
    return res
print(dfs(0,0,[],[]))
