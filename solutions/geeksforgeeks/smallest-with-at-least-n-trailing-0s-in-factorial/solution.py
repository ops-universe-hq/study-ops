class Solution:
    def findNum(self, n):
        l,r = 1,5*n
        while l < r:
            m = (l+r)//2
            x = m
            c = 0
            while x:
                x //= 5
                c += x
            if c >= n:
                r = m
            else:
                l = m+1
        return l
