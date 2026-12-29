class Solution:
    def findCatalan(self, n):
        from math import comb
        return comb(2*n, n)//(n+1)
