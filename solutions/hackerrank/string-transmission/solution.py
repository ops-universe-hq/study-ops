import sys
from operator import add
read=sys.stdin.buffer.readline
P=1000000007
def solve(n,k,s):
    counts={}
    for d in range(1,n+1):
        if n%d: continue
        size=n//d
        dp=[1]+[0]*k
        for j in range(d):
            a=s[j::d].count(b'1')
            b=size-a
            if a>b: a,b=b,a
            if a>=len(dp):
                dp=[]
                break
            if a: dp=dp[:-a]
            h=b-a
            if h<len(dp):
                dp[h:]=map(add,dp[h:],dp)
        counts[d]=(sum(dp)-sum(v for j,v in counts.items() if d%j==0))%P
    return counts[n]
for _ in range(int(read())):
    n,k=map(int,read().split())
    print(solve(n,k,read().strip()))
