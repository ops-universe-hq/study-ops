class Solution:
    def kthFactor(self, n, k):
        for x in range(1,n+1):
            if n%x==0:
                k-=1
                if k==0: return x
        return -1
