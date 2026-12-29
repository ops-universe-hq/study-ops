class Solution:
    def maxSum(self, grid, limits, k):
        from heapq import nlargest
        return sum(nlargest(k,(x for row,limit in zip(grid,limits) for x in nlargest(limit,row))))
