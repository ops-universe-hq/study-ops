import sys
from typing import List

# Increase recursion depth for deep trees
sys.setrecursionlimit(300000)

class Solution:
    def maxSubgraphScore(self, n: int, edges: List[List[int]], good: List[int]) -> List[int]:
        adj = [[] for _ in range(n)]
        for u, v in edges:
            adj[u].append(v)
            adj[v].append(u)

        val = [1 if g == 1 else -1 for g in good]

        dp = [0] * n

        def dfs1(u, p):
            res = val[u]
            for v in adj[u]:
                if v != p:
                    dfs1(v, u)
                    if dp[v] > 0:
                        res += dp[v]
            dp[u] = res

        dfs1(0, -1)

        ans = [0] * n

        # Iterative DFS2 to avoid Python recursion limit and overhead for large trees
        stack = [(0, -1, 0)]

        # Precompute child lists and filtered positive child dp values
        # To make it fast, we can use iterative approach with explicit state

        # Let's write a standard iterative rerooting DFS or use a well-optimized stack.
        # Python recursion for N=10^5 usually passes if recursion limit is set,
        # but function call overhead and time limit can be tight.
        # Wait, the previous TLE was likely due to recursion depth or slow python calls.
        # Let's optimize dfs2 to be iterative.

        pass

# Let's rewrite with a fully iterative solution using BFS/DFS orders.
class Solution:
    def maxSubgraphScore(self, n: int, edges: List[List[int]], good: List[int]) -> List[int]:
        adj = [[] for _ in range(n)]
        for u, v in edges:
            adj[u].append(v)
            adj[v].append(0) # placeholder, actually undirected

        # Re-build adj properly as adjacency list
        adj = [[] for _ in range(n)]
        for u, v in edges:
            adj[u].append(v)
            adj[v].append(u)

        val = [1 if g == 1 else -1 for g in good]

        # BFS to get post-order for bottom-up and pre-order for top-down
        parent = [-1] * n
        order = []
        queue = [0]
        parent[0] = -1

        # Iterative BFS to find parent and topological order
        head = 0
        while head < len(queue):
            u = queue[head]
            head += 1
            order.append(u)
            for v in adj[u]:
                if v != parent[u]:
                    parent[v] = u
                    queue.append(v)

        # Bottom-up DP
        dp = [0] * n
        pos_sum = [0] * n # sum of max(0, dp[v]) for children

        for u in reversed(order):
            res = val[u]
            s = 0
            for v in adj[u]:
                if v != parent[u]:
                    if dp[v] > 0:
                        res += dp[v]
                        s += dp[v]
            dp[u] = res
            pos_sum[u] = s

        # Top-down rerooting
        ans = [0] * n
        up = [0] * n

        for u in order:
            # Calculate answer for u
            # component through children + component through parent (if > 0)
            u_best = val[u] + pos_sum[u]
            if up[u] > 0:
                u_best += up[u]
            ans[u] = u_best

            # Pass to children
            for v in adj[u]:
                if v != parent[u]:
                    # Contribution of v to u's subtree sum
                    v_contrib = dp[v] if dp[v] > 0 else 0
                    rem_from_u = pos_sum[u] - v_contrib
                    new_up = val[u] + rem_from_u
                    if up[u] > 0:
                        new_up += up[u]
                    up[v] = max(0, new_up)

        return ans
