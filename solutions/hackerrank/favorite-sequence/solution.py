import sys,heapq
from collections import defaultdict
it=iter(map(int,sys.stdin.buffer.read().split()))
g=defaultdict(list)
d=defaultdict(int)
for _ in range(next(it)):
    prev=None
    for j in range(next(it)):
        x=next(it)
        d[x]+=int(prev is not None)
        if prev is not None: g[prev].append(x)
        prev=x
h=[x for x in d if not d[x]]
heapq.heapify(h)
a=[]
while h:
    u=heapq.heappop(h)
    a.append(u)
    for v in g[u]:
        d[v]-=1
        if not d[v]: heapq.heappush(h,v)
print(*a)
