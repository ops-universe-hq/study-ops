class Solution:
    def maxStrength(self, nums):
        lo = hi = nums[0]
        for x in nums[1:]:
            candidates = (lo,hi,x,x*lo,x*hi)
            lo,hi = min(candidates),max(candidates)
        return hi
