class Solution:
    def maximumTop(self, nums, k):
        if not k:
            return nums[0]
        if len(nums)==1:
            return -1 if k%2 else nums[0]
        best = max(nums[:k-1],default=-1)
        return max(best,nums[k]) if k<len(nums) else best
