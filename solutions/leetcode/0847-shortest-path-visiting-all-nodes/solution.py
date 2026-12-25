class Solution:
    def shortestPathLength(self, graph):
        n = len(graph)
        q = [(i,1<<i,0) for i in range(n)]
        seen = {(i,1<<i) for i in range(n)}
        for i,mask,d in q:
            if mask==(1<<n)-1:
                return d
            for j in graph[i]:
                m = mask|(1<<j)
                if (j,m) not in seen:
                    seen.add((j,m))
                    q.append((j,m,d+1))
        return -1
