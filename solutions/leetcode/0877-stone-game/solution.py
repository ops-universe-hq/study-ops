class Solution:
    def stoneGame(self, piles):
        dp=piles[:]
        for j in range(1,len(piles)):
            for i in range(j-1,-1,-1):
                dp[i]=max(piles[i]-dp[i+1],piles[j]-dp[i])
        return dp[0]>0
