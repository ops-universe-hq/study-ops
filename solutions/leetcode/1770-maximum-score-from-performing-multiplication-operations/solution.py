class Solution:
    def maximumScore(self, nums, multipliers):
        m = len(multipliers)
        dp = [0]*(m+1)
        for i in reversed(range(m)):
            x = multipliers[i]
            for j in range(i+1):
                a = nums[j]*x+dp[j+1]
                b = nums[j-i-1]*x+dp[j]
                dp[j] = max(a,b)
        return dp[0]
