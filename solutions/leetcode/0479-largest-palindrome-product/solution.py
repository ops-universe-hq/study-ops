class Solution:
    def largestPalindrome(self, n):
        if n==1:
            return 9
        limit = 10**n
        for half in range(limit-1,limit//10-1,-1):
            p = int(str(half)+str(half)[::-1])
            for d in range(limit-1,p//(limit-1)-1,-1):
                if d*d<p:
                    break
                if p%d==0:
                    return p%1337
