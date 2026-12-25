class Solution:
    def arrangeCoins(self, n):
        from math import isqrt
        return (isqrt(8*n+1)-1)//2
