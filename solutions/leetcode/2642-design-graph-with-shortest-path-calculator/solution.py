class Graph:
    def __init__(self, n, edges):
        self.g=[[] for _ in range(n)]
        for e in edges: self.addEdge(e)

    def addEdge(self, edge):
        u,v,w=edge
        self.g[u].append((v,w))

    def shortestPath(self, node1, node2):
        import heapq
        q=[(0,node1)]
        seen=set()
        while q:
            cost,u=heapq.heappop(q)
            if u==node2: return cost
            if u in seen: continue
            seen.add(u)
            for v,w in self.g[u]:
                if v not in seen: heapq.heappush(q,(cost+w,v))
        return -1
