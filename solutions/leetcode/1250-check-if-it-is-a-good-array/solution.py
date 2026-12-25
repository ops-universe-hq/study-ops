class Solution:
    def isGoodArray(self, nums):
        from math import gcd
        return gcd(*nums)==1
