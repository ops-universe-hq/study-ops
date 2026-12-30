class Solution:
    def sumOfPrimesInRange(self, n):
        from math import isqrt
        lo, hi = sorted((n, int(str(n)[::-1])))
        return sum(x for x in range(max(2,lo),hi+1)
                   if all(x%d for d in range(2,isqrt(x)+1)))
