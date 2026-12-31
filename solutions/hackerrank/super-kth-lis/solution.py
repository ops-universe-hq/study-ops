import sys
from itertools import groupby
from bisect import bisect_left
n,k,*a=map(int,sys.stdin.buffer.read().split())
def solve():
    length=[0]*(n+1)
    cnt=[0]*(n+1)
    levels=[[]]
    for i in range(n-1,-1,-1):
        v=a[i]
        j=n-v
        h=ways=0
        while j:
            if length[j]>h: h,ways=length[j],cnt[j]
            elif length[j]==h: ways+=cnt[j]
            j-=j&-j
        h+=1
        ways=min(k,ways or 1)
        if h==len(levels): levels.append([])
        levels[h].append((v,i,ways))
        j=n-v+1
        while j<=n:
            if length[j]<h: length[j],cnt[j]=h,ways
            elif length[j]==h: cnt[j]=min(k,cnt[j]+ways)
            j+=j&-j
    ids=[-1]
    pref=[0,1]
    out=[]
    rank=k
    for level in levels[:0:-1]:
        for v,group in groupby(sorted(level),lambda x:x[0]):
            if out and v<=out[-1]: continue
            pairs=[]
            size=0
            for _,i,w in group:
                p=pref[bisect_left(ids,i)]
                if p:
                    pairs.append((i,p))
                    size+=p*w
            if size<rank:
                rank-=size
                continue
            out.append(v)
            ids=[]
            pref=[0]
            for i,p in pairs:
                ids.append(i)
                pref.append(min(k,pref[-1]+p))
            break
        else: return [-1]
    return out
print(*solve())
