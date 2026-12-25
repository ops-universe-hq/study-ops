class Solution:
    def maximumPrimeDifference(self, nums):
        from math import isqrt
        def prime(x):
            return x>1 and all(x%d for d in range(2,isqrt(x)+1))
        idx=[i for i,x in enumerate(nums) if prime(x)]
        return idx[-1]-idx[0]
