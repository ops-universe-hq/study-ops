class Solution:
    def numTimesAllBlue(self,flips):
        ans=high=0
        for i,x in enumerate(flips,1):
            high=max(high,x)
            ans+=high==i
        return ans
