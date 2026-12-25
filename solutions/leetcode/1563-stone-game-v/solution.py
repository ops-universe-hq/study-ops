class Solution:
    def stoneGameV(self, stoneValue):
        from itertools import accumulate
        from functools import cache
        p = list(accumulate(stoneValue,initial=0))
        @cache
        def dp(i,j):
            best = 0
            for k in range(i+1,j):
                a,b = p[k]-p[i],p[j]-p[k]
                if a<=b and 2*a>best:
                    best = max(best,a+dp(i,k))
                if b<=a:
                    if 2*b<=best:
                        break
                    best = max(best,b+dp(k,j))
            return best
        return dp(0,len(stoneValue))
