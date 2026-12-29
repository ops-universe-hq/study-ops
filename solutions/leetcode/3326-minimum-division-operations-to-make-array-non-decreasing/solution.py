class Solution:
    def minOperations(self, nums):
        from functools import cache
        @cache
        def smallest(x):
            d = 2
            while d*d<=x:
                if x%d==0:
                    return d
                d += 1
            return x
        ops = 0
        prev = nums[-1]
        for x in reversed(nums[:-1]):
            if x>prev:
                x = smallest(x)
                ops += 1
                if x>prev:
                    return -1
            prev = x
        return ops
