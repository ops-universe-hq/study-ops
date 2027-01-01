from math import gcd,lcm
from functools import lru_cache
MOD=1000000007

@lru_cache(None)
def build(m):
    period=1
    for i in range(1,m):
        if gcd(i,m)==1:
            x=i
            k=1
            while x!=1:
                x=x*i%m
                k+=1
            period=lcm(period,k)
    size=m*(period+6)
    dp=[[0]*m for _ in range(size)]
    dp[0][1]=1
    for i in range(1,m+1):
        perm=[(j,i*j%m) for j in range(m)]
        prev=dp[0]
        for row in dp[1:]:
            for j,k in perm:
                row[k]+=prev[j]
            prev=row
    return period,dp

def solve(n,m):
    p,dp=build(m)
    if n<len(dp):
        return [v%MOD for v in dp[n]]
    start=6*m+(n-6*m)%p
    x=(n-start)//p
    ans=[0]*m
    fact=[1]
    for i in range(1,m):
        fact.append(fact[-1]*i%MOD)
    prod=1
    for i in range(m):
        prod=prod*(x-i)%MOD
    for i in range(m):
        scale=prod*pow((x-i)*fact[i]*fact[m-1-i],MOD-2,MOD)%MOD
        if (m-1-i)%2:scale=-scale
        for j,y in enumerate(dp[start+i*p]):
            ans[j]+=scale*y
    return [v%MOD for v in ans]
for _ in range(int(input())):
    print(*solve(*map(int,input().split())))
