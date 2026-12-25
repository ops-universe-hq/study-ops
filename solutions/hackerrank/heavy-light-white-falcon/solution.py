import sys

# Increase recursion depth for deep trees
sys.setrecursionlimit(200000)

class SegmentTree:
    def __init__(self, size):
        self.n = size
        self.tree = [0] * (4 * size)

    def update(self, node, start, end, idx, val):
        if start == end:
            self.tree[node] = val
            return
        mid = (start + end) // 2
        if start <= idx <= mid:
            self.update(2 * node, start, mid, idx, val)
        else:
            self.update(2 * node + 1, mid + 1, end, idx, val)
        self.tree[node] = max(self.tree[2 * node], self.tree[2 * node + 1])

    def query(self, node, start, end, l, r):
        if r < start or end < l:
            return 0
        if l <= start and end <= r:
            return self.tree[node]
        mid = (start + end) // 2
        return max(
            self.query(2 * node, start, mid, l, r),
            self.query(2 * node + 1, mid + 1, end, l, r)
        )

def solve(tree, queries):
    n = len(tree) + 1
    adj = [[] for _ in range(n)]
    for u, v in tree:
        adj[u].append(v)
        adj[v].append(u)

    parent = [0] * n
    depth = [0] * n
    heavy = [-1] * n
    head = [0] * n
    pos = [0] * n
    val = [0] * n

    def dfs1(u, p, d):
        parent[u] = p
        depth[u] = d
        size = 1
        max_sub_size = 0
        for v in adj[u]:
            if v != p:
                sub_size = dfs1(v, u, d + 1)
                size += sub_size
                if sub_size > max_sub_size:
                    max_sub_size = sub_size
                    heavy[u] = v
        return size

    dfs1(0, -1, 0)

    cur_pos = 0

    # Iterative BFS/DFS to build HLD to avoid recursion limit issues if necessary,
    # but with sys.setrecursionlimit, DFS works fine.
    # Let's write iterative or stack-based HLD decomposition just to be safe.

    # Actually, standard stack-based or recursive dfs2:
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

    seg_tree = SegmentTree(n)
    results = []

    for q in queries:
        t, u, x_or_v = q
        if t == 1:
            val[u] = x_or_v
            seg_tree.update(1, 0, n - 1, pos[u], x_or_v)
        else:
            v = x_or_v
            ans = 0
            while head[u] != head[v]:
                if depth[head[u]] > depth[head[v]]:
                    u, v = v, u
                ans = max(ans, seg_tree.query(1, 0, n - 1, pos[head[v]], pos[v]))
                v = parent[head[v]]
            if depth[u] > depth[v]:
                u, v = v, u
            ans = max(ans, seg_tree.query(1, 0, n - 1, pos[u], pos[v]))
            results.append(ans)

    return results

if __name__ == '__main__':
    import os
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
