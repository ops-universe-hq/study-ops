class Solution:
    def countWays(self, nums):
        nums.sort()
        ans = 1+int(nums[0]>0)
        for i in range(1,len(nums)):
            ans += nums[i-1]<i<nums[i]
        return ans
