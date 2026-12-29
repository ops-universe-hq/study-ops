class Solution:
    def deleteAndEarn(self,nums):
        from collections import Counter
        c=Counter(nums)
        prev=-2
        take=skip=0
        for x in sorted(c):
            best=max(take,skip)
            take=x*c[x]+(skip if x==prev+1 else best)
            skip=best
            prev=x
        return max(take,skip)
