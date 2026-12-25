import sys

class Solution:
    def weightedSum(self, parent: list[int], nums: list[int]) -> int:
        n = len(parent)
        adj = [[] for _ in range(n)]
        for i in range(1, n):
            adj[parent[i]].append(i)

        depth = [0] * n
        depth[0] = 1
        h = 1

        stack = [0]
        while stack:
            u = stack.pop()
            if depth[u] > h:
                h = depth[u]
            for v in adj[u]:
                depth[v] = depth[u] + 1
                stack.append(v)

        total_weight = 0
        for i in range(n):
            d = depth[i]
            weight = nums[i] * (h - d + 1)
            total_weight += weight

        return total_weight
