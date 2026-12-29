class Solution:
    def maxTaxiEarnings(self, n, rides):
        ends = [[] for _ in range(n+1)]
        for a,b,tip in rides:
            ends[b].append((a,b-a+tip))
        dp = [0]*(n+1)
        for b in range(1,n+1):
            dp[b] = dp[b-1]
            for a,value in ends[b]:
                dp[b] = max(dp[b],dp[a]+value)
        return dp[n]
