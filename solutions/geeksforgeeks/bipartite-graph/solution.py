class Solution:
    def isBipartite(self, adj: list[list[int]]) -> bool:
        V = len(adj)
        color = [-1] * V

        for i in range(V):
            if color[i] == -1:
                queue = [i]
                color[i] = 0
                while queue:
                    node = queue.pop(0)
                    for neighbor in adj[node]:
                        if color[neighbor] == -1:
                            color[neighbor] = 1 - color[node]
                            queue.append(neighbor)
                        elif color[neighbor] == color[node]:
                            return False
        return True
