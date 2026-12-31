import sys
from itertools import accumulate
from bisect import bisect_right
P=1000000007
it=iter(map(int,sys.stdin.buffer.read().split()))
queries=[(next(it),next(it)) for _ in range(next(it))]
N=max(b for a,b in queries)
dp=[1]+[0]*N
events=[{} for _ in range(N+1)]
for k in range(N,0,-1):
    if k<=56:
        pref=list(accumulate(dp))
        prev=10**10
        for budget in range(k,min(N,k*(k-1)//2)+1):
            rem=budget
            gap=1<<k
            for i in range(k-1,0,-1):
                if i<=rem:
                    rem-=i
                    gap-=1<<i
            if gap<prev:
                if prev<=10**9:
                    for b in range(budget,N+1):
                        e=events[b]
                        e[prev]=e.get(prev,0)-pref[b-budget]
                if gap<=10**9:
                    for b in range(budget,N+1):
                        e=events[b]
                        e[gap]=e.get(gap,0)+pref[b-budget]
                prev=gap
        if k<=2:
            for b in range(k,N+1):
                e=events[b]
                e[2]=e.get(2,0)+pref[b-k]
    for i in range(N,k-1,-1): dp[i]=(dp[i]+dp[i-k])%P
total=list(accumulate(dp))
tables=[]
for e in events:
    keys=sorted(e)
    tables.append((keys,list(accumulate((e[x] for x in keys),initial=0)),list(accumulate((x*e[x] for x in keys),initial=0))))
out=[]
for a,b in queries:
    keys,c,s=tables[b]
    i=bisect_right(keys,a+1)
    out.append(str(((a+1)*(total[b]-c[i])+s[i]-1)%P))
print('\n'.join(out))
