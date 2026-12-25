from collections import deque

class Solution:
    def bfs(self, adj: list[list[int]]) -> list[int]:
        v = len(adj)
        visited = [False] * v
        res = []

        queue = deque([0])
        visited[0] = True

        while queue:
            node = queue.popleft()
            res.append(node)

            for neighbor in adj[node]:
                if not visited[neighbor]:
                    visited[neighbor] = True
                    queue.append(neighbor)

        return res
