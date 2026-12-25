import sys

class Solution:
    def sumOfDistancesInTree(self, n: int, edges: list[list[int]]) -> list[int]:
        sys.setrecursionlimit(10**6)

        graph = [[] for _ in range(n)]
        for u, v in edges:
            graph[u].append(v)
            graph[v].append(u)

        count = [1] * n
        answer = [0] * n

        def dfs(node, parent):
            for neighbor in graph[node]:
                if neighbor != parent:
                    dfs(neighbor, node)
                    count[node] += count[neighbor]
                    answer[node] += answer[neighbor] + count[neighbor]

        def dfs2(node, parent):
            for neighbor in graph[node]:
                if neighbor != parent:
                    answer[neighbor] = answer[node] - count[neighbor] + (n - count[neighbor])
                    dfs2(neighbor, node)

        dfs(0, -1)
        dfs2(0, -1)

        return answer
