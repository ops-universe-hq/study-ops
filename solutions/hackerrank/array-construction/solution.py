from functools import lru_cache
import sys
sys.setrecursionlimit(10000)
@lru_cache(None)
def possible(n,s,t):
    if t<0 or not n: return False
    if t==0: return True
    n=min(n,s)
    if not n: return False
    q,r=divmod(s,n)
    if t>q*n*(n-1)//2+r*(r-1)//2: return False
    return possible(n-1,s,t) or possible(n,s-n,t-n*(n-1)//2)
for _ in range(int(input())):
    n,s,k=map(int,input().split())
    t=(n-1)*s-k
    if t%2 or not possible(n,s,t//2):
        print(-1)
        continue
    t//=2
    a=[]
    val=0
    while n>1:
        while not possible(n-1,s,t):
            val+=1
            s-=n
            t-=n*(n-1)//2
        a.append(val)
        n-=1
    print(*a,val+s)
