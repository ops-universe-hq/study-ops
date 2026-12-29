class Solution:
    def numMovesStonesII(self,stones):
        stones.sort()
        n=len(stones)
        high=max(stones[-1]-stones[1],stones[-2]-stones[0])-n+2
        low=n
        l=0
        for r,x in enumerate(stones):
            while x-stones[l]>=n: l+=1
            count=r-l+1
            if count==n-1 and x-stones[l]==n-2: low=min(low,2)
            else: low=min(low,n-count)
        return [low,high]
