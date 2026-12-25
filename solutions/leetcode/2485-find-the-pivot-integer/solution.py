class Solution:
    def pivotInteger(self, n):
        from math import isqrt
        total = n*(n+1)//2
        x = isqrt(total)
        return x if x*x == total else -1
