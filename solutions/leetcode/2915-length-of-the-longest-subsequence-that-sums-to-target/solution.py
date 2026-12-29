class Solution:
    def lengthOfLongestSubsequence(self, nums, target):
        dp = [0]+[-1]*target
        for x in nums:
            for i in range(target,x-1,-1):
                if dp[i-x]>=0:
                    dp[i] = max(dp[i],dp[i-x]+1)
        return dp[target]
