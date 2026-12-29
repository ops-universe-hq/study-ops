class Solution:
    def getFinalState(self, nums, k, multiplier):
        if multiplier==1:
            return nums
        from heapq import heapify,heapreplace
        h = [(v,i) for i,v in enumerate(nums)]
        heapify(h)
        limit = max(nums)
        while k and h[0][0]*multiplier<=limit:
            v,i = h[0]
            heapreplace(h,(v*multiplier,i))
            k -= 1
        m = 1000000007
        q,r = divmod(k,len(nums))
        factor = pow(multiplier,q,m)
        for j,(v,i) in enumerate(sorted(h)):
            nums[i] = v*factor*(multiplier if j<r else 1)%m
        return nums
