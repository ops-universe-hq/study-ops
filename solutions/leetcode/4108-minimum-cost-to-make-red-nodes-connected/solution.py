class Solution:
    def minCost(self, n, colors, edges):
        adj = [[] for _ in range(n)]
        for u,v in edges:
            adj[u].append(v)
            adj[v].append(u)
        parent = [-1]*n
        order = [0]
        for u in order:
            for v in adj[u]:
                if v != parent[u]:
                    parent[v] = u
                    order.append(v)
        size = [1]*n
        gain = [0]*n
        base = best = 0
        for u in reversed(order):
            if colors[u]=='R':
                base += size[u]
                gain[u] += size[u]
            else:
                gain[u] -= size[u]
            best = max(best,gain[u])
            if u:
                size[parent[u]] += size[u]
                gain[parent[u]] += max(0,gain[u])
        return base-best
