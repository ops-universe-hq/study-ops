class Solution:
    def numWays(self, steps, arrLen):
        width = min(arrLen, steps//2+1)
        dp = [0]*(width+2)
        dp[1] = 1
        for _ in range(steps):
            dp = [0] + [(dp[i-1]+dp[i]+dp[i+1])%1000000007 for i in range(1,width+1)] + [0]
        return dp[1]
