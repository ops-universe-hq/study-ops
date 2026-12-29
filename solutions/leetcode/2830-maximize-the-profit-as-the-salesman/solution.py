class Solution:
    def maximizeTheProfit(self, n, offers):
        ends = [[] for _ in range(n)]
        for a,b,gold in offers:
            ends[b].append((a,gold))
        dp = [0]*(n+1)
        for i,group in enumerate(ends):
            dp[i+1] = dp[i]
            for a,gold in group:
                dp[i+1] = max(dp[i+1],dp[a]+gold)
        return dp[n]
