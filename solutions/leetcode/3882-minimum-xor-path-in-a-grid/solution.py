class Solution:
    def minCost(self, grid):
        dp = [set() for _ in grid[0]]
        dp[0].add(0)
        for row in grid:
            left = set()
            for j,x in enumerate(row):
                left = dp[j] = {v^x for v in left|dp[j]}
        return min(dp[-1])
