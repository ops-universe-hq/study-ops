class Solution:
    def minDays(self, n):
        from math import isqrt
        from functools import cache
        @cache
        def solve(x):
            if not x:
                return -1
            best = 2*x
            for d in range((isqrt(8*x+1)-1)//2,0,-1):
                rest = x-d*(d+1)//2
                if (d+1+1)*rest >= (best-d)*d*(d+2)//2 and best*d <= 2*x:
                    break
                if 2*x >= best*(d+1):
                    break
                if d+isqrt(2*rest) >= best:
                    continue
                best = min(best,d+1+solve(rest))
            return best
        return solve(n)
