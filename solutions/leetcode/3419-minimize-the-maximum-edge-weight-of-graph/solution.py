class Solution:
    def minMaxWeight(self, n, edges, threshold):
        import heapq
        graph = [[] for _ in range(n)]
        for u,v,w in edges:
            graph[v].append((w,u))
        heap = [(0,0)]
        seen = set()
        best = 0
        while heap:
            w,u = heapq.heappop(heap)
            if u in seen:
                continue
            seen.add(u)
            best = max(best,w)
            for cost,v in graph[u]:
                if v not in seen:
                    heapq.heappush(heap,(cost,v))
        return best if len(seen)==n else -1
