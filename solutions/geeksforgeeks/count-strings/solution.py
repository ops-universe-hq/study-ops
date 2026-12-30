class Solution:
    def countStr(self, n):
        return 1+2*n+n*(n-1)*(n+1)//2
