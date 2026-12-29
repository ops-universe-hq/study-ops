class Solution:
    def minRemoval(self, nums, k):
        nums.sort()
        left = best = 0
        for i,x in enumerate(nums):
            while nums[left]*k<x:
                left += 1
            best = max(best,i-left+1)
        return len(nums)-best
