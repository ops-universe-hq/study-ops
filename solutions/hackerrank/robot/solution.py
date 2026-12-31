import sys
from heapq import heappush,heappop
read=sys.stdin.buffer.readline
n=int(read())
h=[(0,0)]
total=0
for i in range(n):
    v,p=map(int,read().split())
    total+=v
    while h[0][1]<i:
        heappop(h)
    if i==n-1:
        print(total-h[0][0])
    elif p:
        heappush(h,(h[0][0]+v,i+p))
