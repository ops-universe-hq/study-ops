class Solution:
    def findMax(self,n,a,b,k):
        from itertools import accumulate
        d=[0]*n
        for i,j,v in zip(a,b,k):
            d[i]+=v
            if j+1<n: d[j+1]-=v
        return max(accumulate(d))
