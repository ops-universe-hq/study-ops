class Solution:
    def maxArrayValue(self, nums):
        ans = nums[-1]
        for x in nums[-2::-1]:
            ans = x+ans if x<=ans else x
        return ans
