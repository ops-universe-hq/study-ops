class Solution:
    def minTime(self, n, s1, s2):
        l,r = 0,n*min(s1,s2)
        while l < r:
            m = (l+r)//2
            if m//s1 + m//s2 >= n:
                r = m
            else:
                l = m+1
        return l
