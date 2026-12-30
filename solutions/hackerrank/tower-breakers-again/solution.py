from functools import lru_cache
@lru_cache(None)
def nim(x):
    g=int(x%2==0)
    while x%2==0: x//=2
    f=3
    while f*f<=x:
        while x%f==0:
            g+=1
            x//=f
        f+=2
    return g+(x>1)
for _ in range(int(input())):
    input()
    g=0
    for x in map(int,input().split()): g^=nim(x)
    print(1 if g else 2)
