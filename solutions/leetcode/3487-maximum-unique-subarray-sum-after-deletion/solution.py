class Solution:
    def maxSum(self, nums):
        positive = {x for x in nums if x > 0}
        return sum(positive) if positive else max(nums)
