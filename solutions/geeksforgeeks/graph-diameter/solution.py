class Solution:
    def diameter(self, adj):
        n = len(adj)
        def farthest(start):
            dist = [-1] * n
            dist[start] = 0
            q = [start]
            for u in q:
                for v in adj[u]:
                    if dist[v] < 0:
                        dist[v] = dist[u] + 1
                        q.append(v)
            end = max(range(n), key=lambda x: dist[x])
            return end, dist[end]
        end, _ = farthest(0)
        return farthest(end)[1]
