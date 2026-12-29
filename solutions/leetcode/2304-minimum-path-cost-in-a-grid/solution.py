class Solution:
    def minPathCost(self, grid, moveCost):
        dp = grid[0][:]
        for prev,row in zip(grid,grid[1:]):
            dp = [x+min(cost+moveCost[v][j] for cost,v in zip(dp,prev)) for j,x in enumerate(row)]
        return min(dp)
