class Solution:
    def maxPathScore(self, grid, k):
        n = len(grid[0])
        dp = [[-1]*(k+1) for _ in range(n)]
        dp[0][0] = 0
        for row in grid:
            left = [-1]*(k+1)
            for j,x in enumerate(row):
                prev = list(map(max,left,dp[j]))
                if x:
                    prev = [-1]+[v+x if v>=0 else -1 for v in prev[:-1]]
                dp[j] = left = prev
        return max(dp[-1])
