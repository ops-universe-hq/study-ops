class Solution:
    def minimumTime(self, n, edges, disappear):
        import heapq
        graph = [[] for _ in range(n)]
        for u,v,w in edges:
            graph[u].append((v,w))
            graph[v].append((u,w))
        dist = [-1]*n
        dist[0] = 0
        heap = [(0,0)]
        while heap:
            t,u = heapq.heappop(heap)
            if dist[u]!=t:
                continue
            for v,w in graph[u]:
                d = t+w
                if d<disappear[v] and (dist[v]<0 or d<dist[v]):
                    dist[v] = d
                    heapq.heappush(heap,(d,v))
        return dist
