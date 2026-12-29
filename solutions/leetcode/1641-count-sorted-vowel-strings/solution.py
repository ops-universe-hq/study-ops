class Solution:
    def countVowelStrings(self,n):
        from math import comb
        return comb(n+4,4)
