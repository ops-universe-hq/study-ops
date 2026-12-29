class Solution:
    def numTilings(self,n):
        d=[1,1,2]
        for i in range(3,n+1):
            d.append((2*d[-1]+d[-3])%1000000007)
        return d[n]
