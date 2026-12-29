class Solution:
    def minCost(self, m, n, waitCost):
        dp = [float('inf')]*n
        dp[0] = 0
        for i in range(m):
            for j in range(n):
                if j:
                    dp[j] = min(dp[j],dp[j-1])
                dp[j] += (i+1)*(j+1)
                if (i or j) and (i,j)!=(m-1,n-1):
                    dp[j] += waitCost[i][j]
        return dp[-1]
