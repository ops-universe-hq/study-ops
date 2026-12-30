class Solution:
    def minimumK(self, nums):
        lo,hi = 1,max(len(nums),max(nums))
        while lo<hi:
            k = (lo+hi)//2
            if sum((v+k-1)//k for v in nums)<=k*k:
                hi = k
            else:
                lo = k+1
        return lo
