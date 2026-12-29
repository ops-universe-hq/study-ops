class Solution:
    def minOperations(self, nums):
        from math import gcd
        n = len(nums)
        if 1 in nums:
            return n-nums.count(1)
        best = n
        for i in range(n):
            g = 0
            for j in range(i,n):
                g = gcd(g,nums[j])
                if g==1:
                    best = min(best,j-i)
                    break
        return -1 if best==n else best+n-1
