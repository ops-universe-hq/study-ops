class Solution:
    def dominantIndex(self, nums):
        idx = nums.index(max(nums))
        return idx if all(nums[idx] >= 2*x for i, x in enumerate(nums) if i != idx) else -1
