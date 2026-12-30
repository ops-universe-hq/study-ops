import sys
from collections import Counter
d=iter(map(int,sys.stdin.buffer.read().split()))
a=Counter(next(d) for _ in range(next(d)))
b=Counter(next(d) for _ in range(next(d)))
missing=sorted(x for x in b if b[x]>a[x])
print(*(missing or [-1]))
