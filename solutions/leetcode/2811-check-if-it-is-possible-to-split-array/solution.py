class Solution:
    def canSplitArray(self, nums, m):
        return len(nums)<=2 or any(a+b>=m for a,b in zip(nums,nums[1:]))
