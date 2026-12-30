import sys
from functools import lru_cache
@lru_cache(None)
def even(k):
    g=1^k
    i=1<<(g.bit_length()-1)
    p=1<<(i-1)
    return p-min(p//2,(1<<(i^g))-1)
a=map(int,sys.stdin.buffer.read().split())
next(a)
sys.stdout.write('\n'.join('1' if n&1 else str(even(n.bit_length())) for n in a))
