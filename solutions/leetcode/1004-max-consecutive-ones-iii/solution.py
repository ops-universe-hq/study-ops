class Solution:
    def longestOnes(self, nums, k):
        left = best = 0
        for right, x in enumerate(nums):
            k -= 1 - x
            while k < 0:
                k += 1 - nums[left]
                left += 1
            best = max(best, right-left+1)
        return best
