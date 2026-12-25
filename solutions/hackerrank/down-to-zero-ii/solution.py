from collections import deque
import os, sys
q = int(sys.stdin.readline())
queries = [int(sys.stdin.readline()) for _ in range(q)]
limit = max(queries, default=0)
dist = [-1] * (limit + 1)
dist[0] = 0
queue = deque([0])
while queue:
    x = queue.popleft()
    nxt = x + 1
    if nxt <= limit and dist[nxt] == -1:
        dist[nxt] = dist[x] + 1
        queue.append(nxt)
    for k in range(2, x + 1):
        nxt = x * k
        if nxt > limit: break
        if dist[nxt] == -1:
            dist[nxt] = dist[x] + 1
            queue.append(nxt)
with open(os.environ['OUTPUT_PATH'], 'w') as f:
    f.write('\n'.join(str(dist[n]) for n in queries) + '\n')
