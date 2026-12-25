class Solution:
    def findKthNumber(self, m, n, k):
        m,n = sorted((m,n))
        lo,hi = 1,m*n
        while lo < hi:
            x = (lo+hi)//2
            if sum(min(n,x//i) for i in range(1,m+1)) >= k:
                hi = x
            else:
                lo = x+1
        return lo
