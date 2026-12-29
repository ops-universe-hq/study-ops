class Solution:
    def findMinimumTime(self, strength, K):
        from functools import cache
        @cache
        def dp(mask):
            if not mask:
                return 0
            power = 1+K*(len(strength)-mask.bit_count())
            return min((x+power-1)//power+dp(mask^(1<<i)) for i,x in enumerate(strength) if mask>>i&1)
        return dp((1<<len(strength))-1)
