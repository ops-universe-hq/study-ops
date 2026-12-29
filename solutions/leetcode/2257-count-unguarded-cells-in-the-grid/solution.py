class Solution:
    def countUnguarded(self, m, n, guards, walls):
        grid = [[0]*n for _ in range(m)]
        for r,c in guards+walls:
            grid[r][c] = 2
        for r,c in guards:
            for dr,dc in ((1,0),(-1,0),(0,1),(0,-1)):
                a,b = r+dr,c+dc
                while 0<=a<m and 0<=b<n and grid[a][b]!=2:
                    grid[a][b] = 1
                    a += dr
                    b += dc
        return sum(row.count(0) for row in grid)
