class Solution:
    def superpalindromesInRange(self, left, right):
        from math import isqrt
        lo,hi = int(left),int(right)
        limit = isqrt(hi)
        ans = 0
        for i in range(1,100001):
            s = str(i)
            a = int(s+s[-2::-1])
            if a>limit:
                break
            for x in (a,int(s+s[::-1])):
                y = x*x
                if lo<=y<=hi and str(y)==str(y)[::-1]:
                    ans += 1
        return ans
