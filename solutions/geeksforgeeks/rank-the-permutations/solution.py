class Solution:
    def findRank(self, s):
        from math import factorial
        return 1+sum(factorial(len(s)-i-1)*sum(x<c for x in s[i+1:]) for i,c in enumerate(s))
