class Solution:
    def winnerSquareGame(self, n):
        dp = [False]*(n+1)
        for i in range(n):
            if not dp[i]:
                for j in range(1,int((n-i)**0.5)+1):
                    dp[i+j*j] = True
        return dp[n]
