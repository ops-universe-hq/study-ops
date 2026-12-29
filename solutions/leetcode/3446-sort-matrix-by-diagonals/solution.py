class Solution:
    def sortMatrix(self, grid):
        n = len(grid)
        for d in range(1-n,n):
            cells = [(i,i-d) for i in range(max(0,d),min(n,n+d))]
            values = sorted((grid[i][j] for i,j in cells),reverse=d>=0)
            for (i,j),v in zip(cells,values):
                grid[i][j] = v
        return grid
