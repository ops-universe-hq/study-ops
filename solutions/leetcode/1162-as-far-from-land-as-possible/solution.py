class Solution:
    def maxDistance(self,grid):
        from collections import deque
        n=len(grid)
        q=deque((i,j) for i in range(n) for j in range(n) if grid[i][j])
        if len(q)==n*n: return -1
        d=-1
        while q:
            d+=1
            for _ in range(len(q)):
                i,j=q.popleft()
                for x,y in ((i+1,j),(i-1,j),(i,j+1),(i,j-1)):
                    if 0<=x<n and 0<=y<n and not grid[x][y]:
                        grid[x][y]=1
                        q.append((x,y))
        return d
