class Solution:
    def maxSumTwoNoOverlap(self,nums,firstLen,secondLen):
        from itertools import accumulate
        p=[0]+list(accumulate(nums))
        def solve(a,b):
            best=ans=0
            for i in range(a,len(p)-b):
                best=max(best,p[i]-p[i-a])
                ans=max(ans,best+p[i+b]-p[i])
            return ans
        return max(solve(firstLen,secondLen),solve(secondLen,firstLen))
