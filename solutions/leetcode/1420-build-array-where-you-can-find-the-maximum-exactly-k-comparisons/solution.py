class Solution:
    def numOfArrays(self, n, m, k):
        dp = [[0]*(m+1) for _ in range(k+1)]
        dp[0][0] = 1
        for i in range(n):
            nxt = [[0]*(m+1) for _ in range(k+1)]
            for c in range(1,min(i+1,k)+1):
                prefix = 0
                for j in range(1,m+1):
                    prefix += dp[c-1][j-1]
                    nxt[c][j] = (prefix+j*dp[c][j])%1000000007
            dp = nxt
        return sum(dp[k])%1000000007
