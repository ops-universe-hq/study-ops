class Solution:
    def numTrees(self,n):
        from math import comb
        return comb(2*n,n)//(n+1)
