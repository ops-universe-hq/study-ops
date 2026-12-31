import sys
from bisect import bisect_left,bisect_right
read=sys.stdin.buffer.readline
n,q,v=map(int,read().split())
pairs=[]
for _ in range(n):
    x,y,f=map(int,read().split())
    pairs.append((y,f))
pairs.sort()
ys=[]
ids={}
a=[]
where=[]
rank=[]
for i,(y,f) in enumerate(pairs):
    ys.append(y)
    if f not in ids:
        ids[f]=len(where)
        where.append([])
    j=ids[f]
    a.append(j)
    rank.append(len(where[j]))
    where[j].append(i)
B=290
jobs=[[] for _ in range(n//B+1)]
out=[0]*q
for i in range(q):
    u,d,t=map(int,read().split())
    l=bisect_left(ys,d)
    r=bisect_right(ys,u)
    if l<r:
        jobs[l//B].append((r,l,i))
def solve():
    for b,queries in enumerate(jobs):
        if not queries:continue
        cnt=[0]*len(where)
        pos=start=(b+1)*B
        best=0
        for r,l,i in sorted(queries):
            while pos<r:
                f=a[pos]
                cnt[f]+=1
                if cnt[f]>best:best=cnt[f]
                pos+=1
            ans=best
            for j in range(l,min(start,r)):
                row=where[a[j]]
                h=rank[j]
                while h+ans<len(row) and row[h+ans]<r:
                    ans+=1
                if j+ans>=r:break
            out[i]=ans
solve()
print(*out,sep='\n')
