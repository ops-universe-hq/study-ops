from typing import List
from collections import deque

class Solution:
    def minimumDiameterAfterMerge(self, edges1: List[List[int]], edges2: List[List[int]]) -> int:
        def get_diameter_and_radius(edges, n):
            if n <= 1:
                return 0, 0

            adj = [[] for _ in range(n)]
            degree = [0] * n
            for u, v in edges:
                adj[u].append(v)
                adj[v].append(u)
                degree[u] += 1
                degree[v] += 1

            queue = deque([i for i in range(n) if degree[i] == 1])
            leaves_removed = 0
            remaining_nodes = n

            while remaining_nodes > 2:
                num_leaves = len(queue)
                remaining_nodes -= num_leaves
                for _ in range(num_leaves):
                    u = queue.popleft()
                    for v in adj[u]:
                        degree[v] -= 1
                        if degree[v] == 1:
                            queue.append(v)
                leaves_removed += 1

            if remaining_nodes == 2:
                return 2 * leaves_removed + 1, leaves_removed + 1
            else:
                return 2 * leaves_removed, leaves_removed

        n = len(edges1) + 1
        m = len(edges2) + 1

        d1, r1 = get_diameter_and_radius(edges1, n)
        d2, r2 = get_diameter_and_radius(edges2, m)

        combined_diameter = r1 + r2 + 1

        return max(d1, d2, combined_diameter)
