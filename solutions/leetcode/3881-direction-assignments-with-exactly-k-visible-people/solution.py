class Solution:
    def countVisiblePeople(self, n, pos, k):
        from math import comb
        return 2*comb(n-1,k)%1000000007
