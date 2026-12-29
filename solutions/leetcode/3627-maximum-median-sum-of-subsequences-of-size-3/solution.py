class Solution:
    def maximumMedianSum(self, nums):
        nums.sort(reverse=True)
        return sum(nums[1:2*(len(nums)//3):2])
