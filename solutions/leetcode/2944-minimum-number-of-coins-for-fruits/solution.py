class Solution:
    def minimumCoins(self, prices):
        n = len(prices)
        dp = [0]*(n+1)
        for i in reversed(range(n)):
            dp[i] = prices[i]+min(dp[i+1:2*i+3])
        return dp[0]
