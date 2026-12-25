class Solution:
    def findSafeWalk(self, grid: list[list[int]], health: int) -> bool:
        import heapq
        m=len(grid);n=len(grid[0]);dist=[[10**9]*n for _ in range(m)];dist[0][0]=grid[0][0];h=[(grid[0][0],0,0)]
        while h:
            cost,i,j=heapq.heappop(h)
            if cost!=dist[i][j]:continue
            if i==m-1 and j==n-1:return cost<health
            for di,dj in ((1,0),(-1,0),(0,1),(0,-1)):
                a=i+di;b=j+dj
                if 0<=a<m and 0<=b<n and cost+grid[a][b]<dist[a][b]:
                    dist[a][b]=cost+grid[a][b];heapq.heappush(h,(dist[a][b],a,b))
        return False
