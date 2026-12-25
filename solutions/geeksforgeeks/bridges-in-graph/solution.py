import sys
sys.setrecursionlimit(1_000_000)

class Solution:
    def findBridges(self, adj):
        n = len(adj)
        entered = [-1] * n
        low = [0] * n
        bridges = []
        timer = 0

        def dfs(node, parent):
            nonlocal timer
            entered[node] = low[node] = timer
            timer += 1
            for neighbor in adj[node]:
                if neighbor == parent:
                    continue
                if entered[neighbor] == -1:
                    dfs(neighbor, node)
                    low[node] = min(low[node], low[neighbor])
                    if low[neighbor] > entered[node]:
                        bridges.append([node, neighbor])
                else:
                    low[node] = min(low[node], entered[neighbor])

        for node in range(n):
            if entered[node] == -1:
                dfs(node, -1)
        return bridges
