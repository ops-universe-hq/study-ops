class Solution:
    def stoneGameVII(self,stones):
        n=len(stones)
        dp=[0]*n
        for i in range(n-2,-1,-1):
            total=stones[i]
            for j in range(i+1,n):
                total+=stones[j]
                dp[j]=max(total-stones[i]-dp[j],total-stones[j]-dp[j-1])
        return dp[-1]
