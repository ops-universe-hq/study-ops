import sys
import os

# Increase recursion depth for deep trees
sys.setrecursionlimit(200000)

def solve(tree_edges, queries):
    n = len(tree_edges) + 1

    # Build adjacency list
    adj = [[] for _ in range(n)]
    for u, v in tree_edges:
        adj[u].append(v)
        adj[v].append(u)

    # Heavy-Light Decomposition without fancy segment trees:
    # Since constraints might be standard, we can use a Binary Lifting LCA + Fenwick Tree on Euler tour,
    # or just flat HLD with a flat array since Python can be optimized.
    # Wait, HLD *is* the standard fancy technique. The prompt says: "Can you help her find a new solution that doesn't require implementing any fancy techniques?"
    # Actually, square root decomposition on tree or Euler tour + Fenwick tree works without HLD.
    # Euler tour + Fenwick tree can handle point updates and path queries?
    # Path sum u to v = sum(u) + sum(v) - sum(lca) - sum(parent(lca)).
    # This requires point update and subtree/path sum.
    # With Euler tour, a subtree is a contiguous range. Path queries can be decomposed if we use centroid decomposition or HLD.
    # But wait, can we just use heavy-light decomposition because Python's recursion and a simple array update/sum works?
    # Let's implement standard HLD as it's very short.

    parent = [0] * n
    depth = [0] * n
    heavy = [-1] * n
    head = [0] * n
    pos = [0] * n
    sz = [0] * n

    def dfs1(u, p, d):
        parent[u] = p
        depth[u] = d
        sz[u] = 1
        max_sub = 0
        h_child = -1
        for v in adj[u]:
            if v != p:
                dfs1(v, u, d + 1)
                sz[u] += sz[v]
                if sz[v] > max_sub:
                    max_sub = sz[v]
                    h_child = v
        heavy[u] = h_child
        return sz[u]

    dfs1(0, -1, 0)

    cur_pos = 0
    def dfs2(u, h):
        nonlocal cur_pos
        head[u] = h
        pos[u] = cur_pos
        cur_pos += 1

        if heavy[u] != -1:
            dfs2(heavy[u], h)

        for v in adj[u]:
            if v != parent[u] and v != heavy[u]:
                dfs2(v, v)

    dfs2(0, 0)

    val = [0] * n
    tree_bit = [0] * (n + 1)

    def update_bit(idx, delta):
        idx += 1
        while idx <= n:
            tree_bit[idx] += delta
            idx += idx & (-idx)

    def query_bit(idx):
        idx += 1
        s = 0
        while idx > 0:
            s += tree_bit[idx]
            idx -= idx & (-idx)
        return s

    def query_range(l, r):
        if l > r:
            return 0
        return query_bit(r) - query_bit(l - 1)

    def query_path(u, v):
        res = 0
        while head[u] != head[v]:
            if depth[head[u]] > depth[head[v]]:
                u, v = v, u
            res += query_range(pos[head[v]], pos[v])
            v = parent[head[v]]
        if depth[u] > depth[v]:
            u, v = v, u
        res += query_range(pos[u], pos[v])
        return res

    results = []
    for q in queries:
        if q[0] == 1:
            _, u, x = q
            diff = x - val[u]
            val[u] = x
            update_bit(pos[u], diff)
        else:
            _, u, v = q
            results.append(query_path(u, v))

    return results

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    first_multiple_input = input().rstrip().split()

    n = int(first_multiple_input[0])

    q = int(first_multiple_input[1])

    tree = []

    for _ in range(n - 1):
        tree.append(list(map(int, input().rstrip().split())))

    queries = []

    for _ in range(q):
        queries.append(list(map(int, input().rstrip().split())))

    result = solve(tree, queries)

    fptr.write('\n'.join(map(str, result)))
    fptr.write('\n')

    fptr.close()
