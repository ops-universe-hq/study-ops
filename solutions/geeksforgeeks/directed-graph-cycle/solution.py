class Solution:
    def isCyclic(self, adj: list[list[int]]) -> bool:
        V = len(adj)
        visited = [0] * V  # 0: unvisited, 1: visiting (in current recursion stack), 2: visited

        def dfs(u):
            visited[u] = 1
            for v in adj[u]:
                if visited[v] == 1:
                    return True
                if visited[v] == 0:
                    if dfs(v):
                        return True
            visited[u] = 2
            return False

        for i in range(V):
            if visited[i] == 0:
                if dfs(i):
                    return True
        return False
