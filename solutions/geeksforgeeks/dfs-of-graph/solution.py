class Solution:
    def dfs(self, adj: list[list[int]]) -> list[int]:
        visited = [False] * len(adj)
        res = []

        def dfs_util(node):
            visited[node] = True
            res.append(node)
            for neighbor in adj[node]:
                if not visited[neighbor]:
                    dfs_util(neighbor)

        dfs_util(0)
        return res
