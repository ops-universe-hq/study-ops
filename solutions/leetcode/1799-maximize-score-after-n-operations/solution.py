class Solution:
    def maxScore(self, nums):
        from math import gcd
        from functools import cache
        n = len(nums)
        pairs = [(1<<i|1<<j,gcd(nums[i],nums[j])) for i in range(n) for j in range(i)]
        @cache
        def dp(mask):
            if not mask:
                return 0
            k = mask.bit_count()//2
            return max(k*v+dp(mask^p) for p,v in pairs if mask&p==p)
        return dp((1<<n)-1)
