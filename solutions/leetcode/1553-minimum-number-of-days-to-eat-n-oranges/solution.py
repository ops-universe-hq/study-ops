class Solution:
    def minDays(self, n):
        from functools import cache
        @cache
        def dp(x):
            if x<2:
                return x
            return 1+min(x%2+dp(x//2),x%3+dp(x//3))
        return dp(n)
