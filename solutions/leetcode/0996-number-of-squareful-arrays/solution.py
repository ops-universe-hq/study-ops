class Solution:
    def numSquarefulPerms(self, nums):
        from functools import cache
        from math import isqrt
        nums.sort()
        @cache
        def dp(prev,mask):
            if not mask:
                return 1
            ans = 0
            for i,x in enumerate(nums):
                if not mask>>i&1:
                    continue
                if i and nums[i-1]==x and mask>>(i-1)&1:
                    continue
                if prev<0 or isqrt(prev+x)**2==prev+x:
                    ans += dp(x,mask^(1<<i))
            return ans
        return dp(-1,(1<<len(nums))-1)
