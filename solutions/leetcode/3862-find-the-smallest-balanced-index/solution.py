class Solution:
    def smallestBalancedIndex(self, nums):
        left = sum(nums)
        right = 1
        for i in reversed(range(len(nums))):
            left -= nums[i]
            if left==right:
                return i
            if right>left:
                break
            right *= nums[i]
        return -1
