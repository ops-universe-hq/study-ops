class Solution:
    def climbStairs(self, n, costs):
        dp = [0]
        for i,x in enumerate(costs,1):
            dp.append(x+min(dp[i-j]+j*j for j in range(1,min(3,i)+1)))
        return dp[n]
