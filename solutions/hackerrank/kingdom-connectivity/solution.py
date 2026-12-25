import sys

def countPaths(n, edges):
    sys.setrecursionlimit(200000)
    MOD = 10**9

    adj = [[] for _ in range(n + 1)]
    rev_adj = [[] for _ in range(n + 1)]

    for u, v in edges:
        adj[u].append(v)
        rev_adj[v].append(u)

    # Find reachable nodes from 1
    visited_from_1 = [False] * (n + 1)
    stack = [1]
    visited_from_1[1] = True
    while stack:
        u = stack.pop()
        for v in adj[u]:
            if not visited_from_1[v]:
                visited_from_1[v] = True
                stack.append(v)

    # Find nodes that can reach n
    visited_to_n = [False] * (n + 1)
    stack = [n]
    visited_to_n[n] = True
    while stack:
        u = stack.pop()
        for v in rev_adj[u]:
            if not visited_to_n[v]:
                visited_to_n[v] = True
                stack.append(v)

    # Relevant nodes are those reachable from 1 AND can reach n
    relevant = [False] * (n + 1)
    for i in range(1, n + 1):
        if visited_from_1[i] and visited_to_n[i]:
            relevant[i] = True

    # Check for cycles in relevant nodes using Tarjan's or simple DFS
    # Actually, we can check if any relevant node is part of a cycle that is also relevant.
    # A cycle exists on a path from 1 to n if a node in the relevant subgraph is in a cycle.
    # Better: find strongly connected components (SCC) on the relevant subgraph.
    # If any SCC of size > 1 has a node, or if a node has a back-edge to itself in the relevant graph.

    # Let's find cycles using DFS color marking: 0=unvisited, 1=visiting, 2=visited
    color = [0] * (n + 1)
    has_cycle = False

    def dfs_cycle(u):
        nonlocal has_cycle
        if has_cycle:
            return
        color[u] = 1
        for v in adj[u]:
            if relevant[v]:
                if color[v] == 1:
                    has_cycle = True
                    return
                elif color[v] == 0:
                    dfs_cycle(v)
        color[u] = 2

    if relevant[1]:
        dfs_cycle(1)

    if has_cycle:
        print("INFINITE PATHS")
        return

    # If no infinite paths, compute number of paths using DP with memoization
    memo = {}

    def count(u):
        if u == n:
            return 1
        if u in memo:
            return memo[u]

        total = 0
        for v in adj[u]:
            if relevant[v]:
                total = (total + count(v)) % MOD
        memo[u] = total
        return total

    print(count(1))

if __name__ == '__main__':
    first_multiple_input = input().rstrip().split()

    nodes = int(first_multiple_input[0])

    m = int(first_multiple_input[1])

    edges = []

    for _ in range(m):
        edges.append(list(map(int, input().rstrip().split())))

    countPaths(nodes, edges)
