class Solution:
    def numMusicPlaylists(self, n, goal, k):
        dp = [1]+[0]*n
        for i in range(goal):
            for j in range(n,0,-1):
                v = dp[j-1]*(n-j+1)+dp[j]*max(0,j-k)
                dp[j] = v%1000000007
            dp[0] = 0
        return dp[n]
