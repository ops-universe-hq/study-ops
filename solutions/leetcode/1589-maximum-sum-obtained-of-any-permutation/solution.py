class Solution:
    def maxSumRangeQuery(self,nums,requests):
        from itertools import accumulate
        diff=[0]*(len(nums)+1)
        for a,b in requests:
            diff[a]+=1
            diff[b+1]-=1
        counts=sorted(accumulate(diff[:-1]))
        return sum(x*y for x,y in zip(sorted(nums),counts))%1000000007
