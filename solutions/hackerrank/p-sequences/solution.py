from itertools import accumulate
from operator import mul
import sys
n,p=map(int,sys.stdin.buffer.read().split())
mod=1000000007
sizes=[]
i=1
while i<=p:
    j=p//(p//i)
    sizes.append(j-i+1)
    i=j+1
dp=[1]*len(sizes)
for _ in range((n-1)//2):
    dp=[x%mod for x in accumulate(map(mul,sizes,dp))]
    dp.reverse()
if n%2:
    print(sum(a*b*b for a,b in zip(sizes,dp))%mod)
else:
    weights=list(map(mul,sizes,dp))
    print(sum(map(mul,reversed(weights),accumulate(weights)))%mod)
