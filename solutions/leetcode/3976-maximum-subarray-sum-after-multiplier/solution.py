class Solution:
    def maxSubarraySum(self, nums, k):
        best = -float('inf')
        for multiply in (True,False):
            before = during = after = -float('inf')
            for x in nums:
                y = x*k if multiply else (x//k if x>=0 else -((-x)//k))
                after = max(after,during)+x
                during = max(0,before,during)+y
                before = max(0,before)+x
                best = max(best,during,after)
        return best
