from typing import List
import sys

# Increase recursion limit for deep trees
sys.setrecursionlimit(300000)

class Solution:
    def maxTargetNodes(self, edges1: List[List[int]], edges2: List[List[int]]) -> List[int]:
        def get_tree_info(edges, num_nodes):
            # Using flat arrays and iterative BFS to avoid recursion overhead and speed up
            adj = [[] for _ in range(num_nodes)]
            for u, v in edges:
                adj[u].append(v)
                adj[v].append(u)

            color = [-1] * num_nodes
            count = [0, 0]

            queue = [0]
            color[0] = 0
            count[0] = 1

            head = 0
            while head < len(queue):
                u = queue[head]
                head += 1
                c = 1 - color[u]
                for v in adj[u]:
                    if color[v] == -1:
                        color[v] = c
                        count[c] += 1
                        queue.append(v)

            return color, count

        n = len(edges1) + 1
        m = len(edges2) + 1

        color1, count1 = get_tree_info(edges1, n)
        _, count2 = get_tree_info(edges2, m)

        max_in_tree2 = max(count2[0], count2[1])

        ans = [0] * n
        for i in range(n):
            c = color1[i]
            ans[i] = count1[c] + max_in_tree2

        return ans
