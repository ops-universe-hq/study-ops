class Solution:
    def sumSubseqWidths(self, nums):
        nums.sort()
        power = 1
        ans = 0
        for a,b in zip(nums,reversed(nums)):
            ans = (ans+power*(a-b))%1000000007
            power = power*2%1000000007
        return ans
