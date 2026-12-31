class Solution:
    def maxDifference(self, nums):
        n = len(nums)
        dp = [0]*(n+1)
        for i in range(n-1,-1,-1):
            x = nums[i]
            dp[i] = x+(dp[i+1] if x%3 else -dp[i+1])
            if i+1<n:
                x += nums[i+1]
                dp[i] = max(dp[i],x+(dp[i+2] if x%3 else -dp[i+2]))
        return dp[0]
