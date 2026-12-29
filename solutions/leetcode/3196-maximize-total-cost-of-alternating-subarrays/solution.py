class Solution:
    def maximumTotalCost(self, nums):
        plus,minus = nums[0],float('-inf')
        for x in nums[1:]:
            plus,minus = max(plus,minus)+x,plus-x
        return max(plus,minus)
