class Solution:
    def minTimeToReach(self, moveTime):
        import heapq
        m,n = len(moveTime),len(moveTime[0])
        heap = [(0,0,0)]
        dist = [[float('inf')]*n for _ in moveTime]
        dist[0][0] = 0
        while heap:
            t,r,c = heapq.heappop(heap)
            if t!=dist[r][c]:
                continue
            if r==m-1 and c==n-1:
                return t
            for a,b in ((r-1,c),(r+1,c),(r,c-1),(r,c+1)):
                if 0<=a<m and 0<=b<n:
                    d = max(t,moveTime[a][b])+1+(r+c)%2
                    if d<dist[a][b]:
                        dist[a][b] = d
                        heapq.heappush(heap,(d,a,b))
