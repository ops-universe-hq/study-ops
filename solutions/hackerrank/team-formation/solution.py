from heapq import heappop,heappush
import sys
it=iter(map(int,sys.stdin.buffer.read().split()))
for _ in range(next(it)):
    n=next(it)
    teams={}
    for x in sorted(next(it) for i in range(n)):
        prev=teams.get(x-1)
        length=heappop(prev)+1 if prev else 1
        heappush(teams.setdefault(x,[]),length)
    print(min((a[0] for a in teams.values() if a),default=0))
