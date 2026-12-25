class Solution:
    def maxScore(self, a: list[int], b: list[int]) -> int:
        dp=[0]+[-10**30]*4
        for x in b:
            for j in range(4,0,-1):dp[j]=max(dp[j],dp[j-1]+a[j-1]*x)
        return dp[4]
