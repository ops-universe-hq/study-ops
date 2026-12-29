class Solution:
    def checkIfSubtree(self, n, edges, queries):
        adj = [[] for _ in range(n+1)]
        for u,v in edges:
            adj[u].append(v)
            adj[v].append(u)
        start, end = [0]*(n+1), [0]*(n+1)
        stack = [(1,0)]
        time = 0
        while stack:
            u,p = stack.pop()
            if u < 0:
                end[-u] = time
                continue
            time += 1
            start[u] = time
            stack.append((-u,p))
            stack.extend((v,u) for v in adj[u] if v != p)
        return [start[b] <= start[a] <= end[b] for a,b in queries]
