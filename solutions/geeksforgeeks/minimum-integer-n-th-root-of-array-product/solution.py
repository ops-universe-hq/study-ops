class Solution:
    def smallestInteger(self, arr):
        from math import prod
        target = prod(arr)
        l,r = min(arr),max(arr)
        while l < r:
            m = (l+r)//2
            if m**len(arr) >= target:
                r = m
            else:
                l = m+1
        return l
