class Solution:
    def countPaths(self, n, roads):
        import heapq
        graph = [[] for _ in range(n)]
        for u,v,cost in roads:
            graph[u].append((v,cost))
            graph[v].append((u,cost))
        dist = [float('inf')]*n
        ways = [0]*n
        dist[0] = 0
        ways[0] = 1
        heap = [(0,0)]
        while heap:
            d,u = heapq.heappop(heap)
            if d != dist[u]:
                continue
            for v,cost in graph[u]:
                nd = d+cost
                if nd < dist[v]:
                    dist[v] = nd
                    ways[v] = ways[u]
                    heapq.heappush(heap,(nd,v))
                elif nd == dist[v]:
                    ways[v] = (ways[v]+ways[u])%1000000007
        return ways[-1]
