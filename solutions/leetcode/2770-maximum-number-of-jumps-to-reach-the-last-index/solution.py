class Solution:
    def maximumJumps(self, nums, target):
        dp = [-1]*len(nums)
        dp[0] = 0
        for i,x in enumerate(nums):
            if dp[i]>=0:
                for j in range(i+1,len(nums)):
                    if abs(nums[j]-x)<=target:
                        dp[j] = max(dp[j],dp[i]+1)
        return dp[-1]
