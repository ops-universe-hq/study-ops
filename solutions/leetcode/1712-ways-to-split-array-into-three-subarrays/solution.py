class Solution:
    def waysToSplit(self,nums):
        from itertools import accumulate
        from bisect import bisect_left,bisect_right
        p=list(accumulate(nums))
        n=len(nums)
        total=0
        for i in range(n-2):
            a=bisect_left(p,2*p[i],i+1,n-1)
            b=bisect_right(p,(p[-1]+p[i])//2,a,n-1)
            total+=b-a
        return total%1000000007
