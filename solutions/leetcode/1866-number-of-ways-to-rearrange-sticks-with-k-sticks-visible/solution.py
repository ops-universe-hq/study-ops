class Solution:
    def rearrangeSticks(self, n, k):
        dp = [1]+[0]*k
        for size in range(1,n+1):
            for j in range(min(size,k),0,-1):
                dp[j] = (dp[j-1]+(size-1)*dp[j])%1000000007
            dp[0] = 0
        return dp[k]
