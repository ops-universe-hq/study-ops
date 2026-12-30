class Solution:
    def resilientSubarray(self, nums, k):
        from math import gcd
        prev = -1
        best = 1
        for i,x in enumerate(nums):
            r = x%k
            if r != prev:
                start = i
                step = k//gcd(r,k)
                prev = r
            best = max(best,1+(i-start)//step*step)
        return best
