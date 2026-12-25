def roadsAndLibraries(n, c_lib, c_road, cities):
    if c_lib <= c_road: return n * c_lib
    graph = [[] for _ in range(n + 1)]
    for u, v in cities:
        graph[u].append(v); graph[v].append(u)
    seen = [False] * (n + 1)
    cost = 0
    for start in range(1, n + 1):
        if seen[start]: continue
        seen[start] = True
        stack = [start]
        size = 0
        while stack:
            u = stack.pop(); size += 1
            for v in graph[u]:
                if not seen[v]: seen[v] = True; stack.append(v)
        cost += c_lib + (size - 1) * c_road
    return cost
import os
q=int(input().strip())
with open(os.environ['OUTPUT_PATH'],'w') as f:
    for _ in range(q):
        n,m,c_lib,c_road=map(int,input().split())
        cities=[tuple(map(int,input().split())) for _ in range(m)]
        f.write(str(roadsAndLibraries(n,c_lib,c_road,cities))+'\n')
