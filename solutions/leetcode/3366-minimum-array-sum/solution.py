class Solution:
    def minArraySum(self, nums, k, op1, op2):
        from functools import cache
        @cache
        def dp(i,a,b):
            if i==len(nums):
                return 0
            x = nums[i]
            h = (x+1)//2
            best = x+dp(i+1,a,b)
            if a:
                best = min(best,h+dp(i+1,a-1,b))
            if b and x>=k:
                best = min(best,x-k+dp(i+1,a,b-1))
                if a:
                    v = h-k if h>=k else (x-k+1)//2
                    best = min(best,v+dp(i+1,a-1,b-1))
            return best
        return dp(0,op1,op2)
