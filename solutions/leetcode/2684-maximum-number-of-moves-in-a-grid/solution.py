class Solution:
    def maxMoves(self, grid):
        m,n = len(grid),len(grid[0])
        rows = set(range(m))
        for j in range(1,n):
            rows = {r for i in rows for r in (i-1,i,i+1) if 0<=r<m and grid[r][j]>grid[i][j-1]}
            if not rows:
                return j-1
        return n-1
