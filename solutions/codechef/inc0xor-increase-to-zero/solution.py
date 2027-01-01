import sys
from heapq import heappush,heapreplace
from functools import reduce
from operator import xor
input=sys.stdin.buffer.readline

def solve(a):
    z=reduce(xor,a)
    if not z:return 0
    low=z.bit_length()-1
    high=max(a).bit_length()
    pools=[]
    for i in range(high+1):
        b=1<<i
        mask=b-1
        pool=[]
        cutoff=-1
        for j,x in enumerate(a):
            if x&b:continue
            y=x&mask
            if y<=cutoff:continue
            if len(pool)<64:
                heappush(pool,(y,j))
            else:
                heapreplace(pool,(y,j))
            if len(pool)==64:cutoff=pool[0][0]
        pool.sort(reverse=True)
        pools.append(pool)
    best=1<<65
    for i in range(low,high+1):
        k=1 if i==low else 2
        if len(pools[i])<k:continue
        removed=set()
        cost=0
        rem=z
        for y,j in pools[i][:k]:
            removed.add(j)
            cost+=(1<<i)-y
            rem^=y
        if cost>=best:continue
        for t in range(i-1,-1,-1):
            b=1<<t
            if rem&b:
                cost+=b
                for y,j in pools[t]:
                    if j not in removed:
                        removed.add(j)
                        cost-=y
                        rem^=y
                        break
        best=min(best,cost)
    return best
for _ in range(int(input())):
    input()
    print(solve(list(map(int,input().split()))))
