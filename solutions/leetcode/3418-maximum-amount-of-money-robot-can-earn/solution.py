class Solution:
    def maximumAmount(self, coins):
        neg = float('-inf')
        dp = [[neg]*3 for _ in coins[0]]
        dp[0] = [0]*3
        for row in coins:
            left = [neg]*3
            for j,x in enumerate(row):
                prev = list(map(max,left,dp[j]))
                left = dp[j] = [max(prev[k]+x,prev[k-1] if k else neg) for k in range(3)]
        return dp[-1][2]
