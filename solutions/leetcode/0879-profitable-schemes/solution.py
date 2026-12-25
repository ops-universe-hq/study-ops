class Solution:
    def profitableSchemes(self, n, minProfit, group, profit):
        m = minProfit
        dp = [[0]*(m+1) for _ in range(n+1)]
        dp[0][0] = 1
        for g,p in zip(group,profit):
            for i in range(n,g-1,-1):
                for j,v in enumerate(dp[i-g]):
                    k = min(m,j+p)
                    dp[i][k] = (dp[i][k]+v)%1000000007
        return sum(row[m] for row in dp)%1000000007
