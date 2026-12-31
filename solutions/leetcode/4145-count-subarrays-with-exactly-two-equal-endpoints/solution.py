class Solution:
    def countSubarrays(self, nums):
        return len(nums)-len(set(nums))
