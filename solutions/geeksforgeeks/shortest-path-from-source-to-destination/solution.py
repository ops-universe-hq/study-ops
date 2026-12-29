class Solution:
    def shortestPath(self, adj, src, dest):
        from heapq import heappush,heappop
        dist = {dest:0}
        heap = [(0,dest)]
        while heap:
            cost,u = heappop(heap)
            if dist[u]!=cost: continue
            for v,w in adj[u-1]:
                if cost+w<dist.get(v,float('inf')):
                    dist[v] = cost+w
                    heappush(heap,(cost+w,v))
        if src not in dist:
            return [-1]
        path = [src]
        while src!=dest:
            src = min(v for v,w in adj[src-1] if dist[v]+w==dist[src])
            path.append(src)
        return path
