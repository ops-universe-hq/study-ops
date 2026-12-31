import sys
from functools import reduce
from operator import xor
it=iter(map(int,sys.stdin.buffer.read().split()))
def solve(a):
    mismatch=reduce(xor,a)
    if not mismatch: return 0
    best=10**30
    for top in range(mismatch.bit_length()-1,max(a).bit_length()+1):
        b=1<<top
        vals=[x%(2*b) for x in a]
        cost=0
        first=True
        while b:
            odd=reduce(xor,vals)&b
            need=1 if odd else (2 if first else 0)
            options=sorted((x,i) for i,x in enumerate(vals) if x<b)
            if len(options)<need: break
            for j in range(need):
                x,i=options[-1-j]
                vals[i]=b
                cost+=b-x
            vals=[x&(b-1) for x in vals]
            first=False
            b>>=1
        if not b: best=min(best,cost)
    return best
for _ in range(next(it)):
    print(solve([next(it) for _ in range(next(it))]))
