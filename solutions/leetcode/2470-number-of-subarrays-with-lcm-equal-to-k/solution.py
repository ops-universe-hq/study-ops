class Solution:
    def subarrayLCM(self, nums, k):
        from math import lcm
        ans = 0
        for i in range(len(nums)):
            value = 1
            for j in range(i,len(nums)):
                value = lcm(value,nums[j])
                if k%value:
                    break
                ans += value==k
        return ans
