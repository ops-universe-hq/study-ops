class Solution:
    def longestArithSeqLength(self,nums):
        dp=[{} for _ in nums]
        ans=2
        for i,x in enumerate(nums):
            for j in range(i):
                d=x-nums[j]
                dp[i][d]=dp[j].get(d,1)+1
                ans=max(ans,dp[i][d])
        return ans
