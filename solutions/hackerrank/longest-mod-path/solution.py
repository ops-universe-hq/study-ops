import math
import os
import random
import re
import sys

def longestModPath(corridor, queries):
    N = len(corridor)
    adj = [[] for _ in range(N + 1)]
    for u, v, x in corridor:
        adj[u].append((v, x))
        adj[v].append((u, -x))

    dist = [0] * (N + 1)
    visited = [False] * (N + 1)
    stack = [1]
    visited[1] = True

    while stack:
        u = stack.pop()
        for v, x in adj[u]:
            if not visited[v]:
                visited[v] = True
                dist[v] = dist[u] + x
                stack.append(v)

    cycle_diffs = []

    edge_visited = set()
    parent = [0] * (N + 1)
    edge_weight = [0] * (N + 1)
    depth = [0] * (N + 1)

    stack = [1]
    visited_cycle = [False] * (N + 1)
    visited_cycle[1] = True

    while stack:
        u = stack.pop()
        for v, x in adj[u]:
            if not visited_cycle[v]:
                visited_cycle[v] = True
                parent[v] = u
                edge_weight[v] = x
                depth[v] = depth[u] + 1
                stack.append(v)
            else:
                if v != parent[u]:
                    net = dist[u] - dist[v] + x
                    cycle_diffs.append(abs(net))

    def gcd(a, b):
        while b:
            a, b = b, a % b
        return a

    g = 0
    for val in cycle_diffs:
        g = gcd(g, val)

    results = []
    for S, E, M in queries:
        diff = dist[E] - dist[S]
        rem = diff % M
        if rem < 0:
            rem += M

        cur_g = gcd(g, M)

        if cur_g == 0:
            results.append(rem)
        else:
            max_val = rem
            steps = (M - 1 - rem) // cur_g
            max_val = rem + steps * cur_g
            results.append(max_val)

    return results

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    n = int(input().strip())

    corridor = []

    for _ in range(n):
        corridor.append(list(map(int, input().rstrip().split())))

    q = int(input().strip())

    queries = []

    for _ in range(q):
        queries.append(list(map(int, input().rstrip().split())))

    result = longestModPath(corridor, queries)

    fptr.write('\n'.join(map(str, result)))
    fptr.write('\n')

    fptr.close()
