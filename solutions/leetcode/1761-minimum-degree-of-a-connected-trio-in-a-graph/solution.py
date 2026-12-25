class Solution:
    def minTrioDegree(self, n, edges):
        adj = [set() for _ in range(n+1)]
        for a,b in edges:
            adj[a].add(b)
            adj[b].add(a)
        order = sorted(range(1,n+1),key=lambda i:len(adj[i]))
        rank = {v:i for i,v in enumerate(order)}
        higher = [set() for _ in adj]
        for a,b in edges:
            if rank[a]>rank[b]:
                a,b = b,a
            higher[a].add(b)
        best = 3*n
        for a in order:
            if len(adj[a])*3>=best:
                break
            for b in higher[a]:
                for c in higher[a]&higher[b]:
                    best = min(best,len(adj[a])+len(adj[b])+len(adj[c]))
        return -1 if best==3*n else best-6
