class Solution:
    def maxConsistentColumns(self,grid,limit):
        n=len(grid[0])
        dp=[1]*n
        for i in range(n):
            for j in range(i-1,-1,-1):
                if dp[j]>=dp[i] and all(abs(row[i]-row[j])<=limit for row in grid):
                    dp[i]=dp[j]+1
        return max(dp)
