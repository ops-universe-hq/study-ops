class Solution:
    def maxScore(self, nums, x):
        dp = [-10**18]*2
        dp[nums[0]%2] = nums[0]
        for v in nums[1:]:
            p = v%2
            dp[p] = v+max(dp[p],dp[1-p]-x)
        return max(dp)
