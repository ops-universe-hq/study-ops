class Solution:
    def isPossible(self, a, b, c):
        m = max(a,b,c)
        return m<=2*(a+b+c-m+1)
