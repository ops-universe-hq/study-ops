import heapq, sys
read=sys.stdin.readline
heap=[]
live=set()
for _ in range(int(read())):
    q=list(map(int,read().split()))
    if q[0]==1:
        heapq.heappush(heap,q[1])
        live.add(q[1])
    elif q[0]==2: live.discard(q[1])
    else:
        while heap[0] not in live: heapq.heappop(heap)
        print(heap[0])
