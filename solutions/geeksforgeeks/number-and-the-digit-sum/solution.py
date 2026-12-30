class Solution:
    def numberCount(self, n, k):
        l,r = 1,n+1
        while l < r:
            m = (l+r)//2
            if m-sum(map(int,str(m))) >= k:
                r = m
            else:
                l = m+1
        return n+1-l
