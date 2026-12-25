class Solution:
    def numberOfArithmeticSlices(self, nums):
        dp = [{} for x in nums]
        ans = 0
        for i,x in enumerate(nums):
            for j in range(i):
                d = x-nums[j]
                a = dp[j].get(d,0)
                ans += a
                dp[i][d] = dp[i].get(d,0)+a+1
        return ans
