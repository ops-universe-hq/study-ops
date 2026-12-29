class Solution:
    def numPairsDivisibleBy60(self,time):
        counts=[0]*60
        ans=0
        for x in time:
            ans+=counts[-x%60]
            counts[x%60]+=1
        return ans
