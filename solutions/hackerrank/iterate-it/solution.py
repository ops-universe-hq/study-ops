import sys
from math import gcd
from functools import reduce
n,*a=map(int,sys.stdin.buffer.read().split())
def run(a):
    rep=0
    while True:
        a=sorted(set(a))
        rep+=1
        if len(a)==1: return rep
        lo=a[0]
        d=reduce(gcd,(v-lo for v in a))
        a=[(v-lo)//d for v in a]
        high=a[-1]
        if any(y-x==1 for x,y in zip(a,a[1:])):
            return rep+high
        if len(a)<180:
            a={y-x for i,x in enumerate(a) for y in a[i+1:]}
        else:
            bits=0
            for x in a: bits|=1<<x
            z=0
            for x in a: z|=bits>>x
            z^=1
            if z&(z>>1):
                return rep+high+2-(z&-z).bit_length()
            a=[i for i,b in enumerate(bin(z)[:1:-1]) if b=='1']
print(run(a))
