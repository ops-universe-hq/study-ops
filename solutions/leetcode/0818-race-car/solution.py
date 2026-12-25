class Solution:
    def racecar(self, target):
        from functools import cache
        @cache
        def dp(x):
            n = x.bit_length()
            if x==(1<<n)-1:
                return n
            best = n+1+dp((1<<n)-1-x)
            for j in range(n-1):
                gap = x-(1<<(n-1))+(1<<j)
                best = min(best,n+j+1+dp(gap))
            return best
        return dp(target)
