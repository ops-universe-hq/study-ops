from collections import deque
class Solution:
    def orangesRotting(self, grid):
        m, n = len(grid), len(grid[0])
        q = deque((i,j,0) for i in range(m) for j in range(n) if grid[i][j] == 2)
        fresh = sum(row.count(1) for row in grid)
        time = 0
        while q:
            i,j,time = q.popleft()
            for x,y in ((i+1,j),(i-1,j),(i,j-1),(i,j+1)):
                if 0 <= x < m and 0 <= y < n and grid[x][y] == 1:
                    grid[x][y] = 2
                    fresh -= 1
                    q.append((x,y,time+1))
        return -1 if fresh else time
