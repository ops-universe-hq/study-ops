class Solution:
    def countGoodArrays(self, n, m, k):
        from math import comb
        p = 1000000007
        a = comb(n-1,k)%p
        return a*m*pow(m-1,n-1-k,p)%p
