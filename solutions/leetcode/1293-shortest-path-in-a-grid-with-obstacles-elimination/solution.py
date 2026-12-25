class Solution:
    def shortestPath(self, grid, k):
        from collections import deque
        m,n = len(grid),len(grid[0])
        if k>=m+n-2:
            return m+n-2
        q = deque([(0,0,k,0)])
        best = [[-1]*n for _ in grid]
        best[0][0] = k
        while q:
            i,j,b,d = q.popleft()
            if i==m-1 and j==n-1:
                return d
            for x,y in ((i+1,j),(i-1,j),(i,j+1),(i,j-1)):
                if 0<=x<m and 0<=y<n:
                    left = b-grid[x][y]
                    if left>best[x][y]:
                        best[x][y] = left
                        q.append((x,y,left,d+1))
        return -1
