class Solution:
    def maxCollectedFruits(self, fruits):
        n = len(fruits)
        def side(grid):
            dp = [-10**15]*(n+1)
            dp[n-1] = grid[0][-1]
            for i in range(1,n-1):
                nxt = [-10**15]*(n+1)
                for j in range(i+1,n):
                    nxt[j] = grid[i][j]+max(dp[j-1],dp[j],dp[j+1])
                dp = nxt
            return dp[n-1]
        diagonal = sum(fruits[i][i] for i in range(n))
        return diagonal+side(fruits)+side(list(zip(*fruits)))
