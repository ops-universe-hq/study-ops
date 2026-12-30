from bisect import bisect_left
from math import isqrt
a=[int(input()) for _ in range(int(input()))]
f=[1]
limit=max(a)
while f[-1]<limit:
    n=len(f)
    f.append(sum(f[n-i*i] for i in range(1,isqrt(n)+1)))
for x in a: print(bisect_left(f,x))
