import sys
from typing import List

# Increase recursion depth for deep trees
sys.setrecursionlimit(200000)

class Solution:
    def minimumFlips(self, n: int, edges: List[List[int]], start: str, target: str) -> List[int]:
        adj = [[] for _ in range(n)]
        for i, (u, v) in enumerate(edges):
            adj[u].append((v, i))
            adj[v].append((u, i))

        diff = [0] * n
        for i in range(n):
            if start[i] != target[i]:
                diff[i] = 1

        ans = []

        # Post-order traversal to uniquely determine edge toggles.
        # Since the tree is connected, for any leaf node u with parent v,
        # the only edge that can change diff[u] is (u, v).
        # Thus, if diff[u] == 1, we MUST toggle edge (u, v).

        visited = [False] * n

        # Using an iterative post-order traversal to avoid recursion limit issues if needed,
        # but with sys.setrecursionlimit, a standard DFS works well enough for 10^5 nodes.
        # To be safe against Python's stack limit with 10^5, we can use iterative DFS.

        parent = [-1] * n
        edge_to_parent = [-1] * n
        order = []

        stack = [0]
        visited[0] = True

        while stack:
            u = stack.pop()
            order.append(u)
            for v, idx in adj[u]:
                if not visited[v]:
                    visited[v] = True
                    parent[v] = u
                    edge_to_parent[v] = idx
                    stack.append(v)

        # Process in reverse order (bottom-up)
        for u in reversed(order):
            if diff[u] == 1:
                p = parent[u]
                if p != -1:
                    idx = edge_to_parent[u]
                    ans.append(idx)
                    diff[u] ^= 1
                    diff[p] ^= 1

        # After processing all nodes, root (0) must have diff[0] == 0.
        if diff[0] == 1:
            return [-1]

        ans.sort()
        return ans
