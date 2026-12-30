import sys
from functools import cmp_to_key
from bisect import bisect_right
read=sys.stdin.buffer.readline
n,q=map(int,read().split())
s=read().strip()
prev={}
dist=[]
for i,c in enumerate(s):
    dist.append(i-prev.get(c,-n))
    prev[c]=i
# Prefixes up to 64 characters, normalized at each start.
prefix=[None]*n
buf=bytearray(n)
nextpos={}
for i in range(n-1,-1,-1):
    c=s[i]
    j=nextpos.get(c,n)
    if j<n and j-i<64: buf[j]=j-i
    nextpos[c]=i
    prefix[i]=bytes(buf[i:i+64])
order=sorted(range(n),key=prefix.__getitem__)
mask=(1<<64)-1
B=1000003
pw=[1]
h=[0]
for v in dist:
    pw.append(pw[-1]*B&mask)
    h.append((h[-1]*B+v)&mask)
corr={}
def prepare(i):
    # Prefix hashes subtract distances pointing before this suffix.
    z=0
    pos=[i]
    val=[h[i]]
    for j in sorted(nextpos.values()):
        z=(z*pw[j+1-pos[-1]]+dist[j])&mask
        pos.append(j+1)
        val.append((h[i]*pw[j+1-i]+z)&mask)
    corr[i]=pos,val
def value(i,k):
    p,v=corr[i]
    j=i+k
    b=bisect_right(p,j)-1
    return (h[j]-v[b]*pw[j-p[b]])&mask
def common(i,j):
    lo=64
    hi=n-max(i,j)+1
    while lo+1<hi:
        mid=(lo+hi)//2
        if value(i,mid)==value(j,mid): lo=mid
        else: hi=mid
    return lo
def compare(i,j):
    k=common(i,j)
    if k==n-max(i,j): return j-i
    x,y=dist[i+k],dist[j+k]
    return (x if x<=k else 0)-(y if y<=k else 0)
edges=[]
ties=set()
for i,j in zip(order,order[1:]):
    if prefix[i]==prefix[j]: ties.update((i,j))
nextpos={}
for i in range(n-1,-1,-1):
    nextpos[s[i]]=i
    if i in ties: prepare(i)
i=0
while i<n:
    j=i+1
    while j<n and prefix[order[i]]==prefix[order[j]]: j+=1
    if j>i+1:
        order[i:j]=sorted(order[i:j],key=cmp_to_key(compare))
    i=j
for i,j in zip(order,order[1:]):
    x,y=prefix[i],prefix[j]
    if x==y: k=common(i,j)
    else:
        k=0
        while k<len(x) and x[k]==y[k]: k+=1
    edges.append((k,i,j))
edges.sort()
queries=[]
for i in range(q):
    l,r=map(int,read().split())
    queries.append((r-l+1,l-1,i))
p=[-1]*n
def root(i):
    while p[i]>=0:
        if p[p[i]]>=0: p[i]=p[p[i]]
        i=p[i]
    return i
ans=[0]*q
for k,i,j in sorted(queries,reverse=True):
    while edges and edges[-1][0]>=k:
        _,u,v=edges.pop()
        a,b=root(u),root(v)
        if p[a]>p[b]: a,b=b,a
        p[a]+=p[b]
        p[b]=a
    ans[j]=-p[root(i)]
print(*ans,sep='\n')
