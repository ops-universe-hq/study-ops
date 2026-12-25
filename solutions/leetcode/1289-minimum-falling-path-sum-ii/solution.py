class Solution:
    def minFallingPathSum(self, grid):
        from heapq import nsmallest
        dp = grid[0]
        for row in grid[1:]:
            (a,i),(b,j) = nsmallest(2,((x,k) for k,x in enumerate(dp)))
            dp = [x+(b if k==i else a) for k,x in enumerate(row)]
        return min(dp)
