import sys

class Solution:
    def evenSumSubgraphs(self, nums: list[int], edges: list[list[int]]) -> int:
        n = len(nums)
        adj = [[] for _ in range(n)]
        for u, v in edges:
            adj[u].append(v)
            adj[v].append(u)

        # Since n <= 13, we can use DP with bitmask.
        # But wait, we need the subgraph to be connected AND have even sum of node values.
        # Connectedness usually requires component-based DP or subset DP.
        # With n <= 13, 2^13 = 8192, we can iterate through all subsets.

        # Check connectivity for all subsets.
        # Or even better, let's precalculate connectivity for all masks.
        connected = [False] * (1 << n)

        for mask in range(1, 1 << n):
            # Find the first node in mask
            start = -1
            for i in range(n):
                if (mask >> i) & 1:
                    start = i
                    break

            # BFS/DFS to count reachable nodes in mask from start
            visited = 0
            queue = [start]
            visited |= (1 << start)

            while queue:
                u = queue.pop(0)
                for v in adj[u]:
                    if (mask >> v) & 1 and not ((visited >> v) & 1):
                        visited |= (1 << v)
                        queue.append(v)

            if visited == mask:
                connected[mask] = True

        # Now we want to count connected subsets with even sum.
        # Wait, the problem says "non-empty subset s of nodes... induced subgraph of s is connected".
        # If the graph is disconnected overall, connected subsets can still exist for each connected component.
        # Actually, if a subset is connected, it must be fully contained within one of the connected components of the original graph (unless it's empty, but subsets are non-empty).
        # Wait, if a subset is connected, all its nodes must be in the same connected component of the original graph!
        # So we can just find connected components of the graph, and for each component, solve the problem independently, then combine?
        # No, wait. The problem asks for the number of connected subsets in the *entire* graph.
        # Since any connected subset must lie entirely within a single connected component of the original graph,
        # the total number of valid connected subsets in the whole graph is simply the sum of valid connected subsets over all connected components of the original graph!
        # Wait, is that true? Yes! A connected graph cannot have edges between different connected components. Thus, any subset of nodes that induces a connected subgraph must be a subset of a single connected component.
        # So we can decompose the graph into connected components.

        visited_global = [False] * n
        components = []

        for i in range(n):
            if not visited_global[i]:
                comp = []
                queue = [i]
                visited_global[i] = True
                while queue:
                    u = queue.pop(0)
                    comp.append(u)
                    for v in adj[u]:
                        if not visited_global[v]:
                            visited_global[v] = True
                            queue.append(v)
                components.append(comp)

        total_ans = 0

        for comp in components:
            k = len(comp)
            comp_set = set(comp)
            # Map original node index to 0..k-1
            orig_to_new = {node: idx for idx, node in enumerate(comp)}

            sub_adj = [[] for _ in range(k)]
            sub_nums = [nums[node] for node in comp]

            for u in comp:
                for v in adj[u]:
                    if v in comp_set and u < v:
                        sub_adj[orig_to_new[u]].append(orig_to_new[v])
                        sub_adj[orig_to_new[v]].append(orig_to_new[u])

            # Now solve for this component (which is connected)
            # n <= 13, k <= 13
            # We can use DP or just iterate over all 2^k subsets.
            comp_ans = 0
            for mask in range(1, 1 << k):
                # Check if connected
                start = -1
                for i in range(k):
                    if (mask >> i) & 1:
                        start = i
                        break

                visited = 0
                queue = [start]
                visited |= (1 << start)
                while queue:
                    u = queue.pop(0)
                    for v in sub_adj[u]:
                        if (mask >> v) & 1 and not ((visited >> v) & 1):
                            visited |= (1 << v)
                            queue.append(v)

                if visited == mask:
                    # Check sum of node values
                    s_val = 0
                    for i in range(k):
                        if (mask >> i) & 1:
                            s_val += sub_nums[i]
                    if s_val % 2 == 0:
                        comp_ans += 1

            total_ans += comp_ans

        return total_ans
