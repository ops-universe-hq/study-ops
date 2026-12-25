class Solution:
    def maxProduct(self, nums):
        hi = lo = best = nums[0]
        for x in nums[1:]:
            options = x, x*hi, x*lo
            hi, lo = max(options), min(options)
            best = max(best, hi)
        return best
