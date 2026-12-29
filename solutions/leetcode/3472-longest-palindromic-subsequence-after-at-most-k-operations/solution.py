class Solution:
    def longestPalindromicSubsequence(self, s, k):
        n = len(s)
        dp = [[0]*(k+1) for _ in range(n)]
        for i in range(n-1,-1,-1):
            diagonal = [0]*(k+1)
            dp[i] = [1]*(k+1)
            for j in range(i+1,n):
                d = abs(ord(s[i])-ord(s[j]))
                d = min(d,26-d)
                old = dp[j]
                cur = list(map(max,old,dp[j-1]))
                for budget in range(d,k+1):
                    cur[budget] = max(cur[budget],2+diagonal[budget-d])
                dp[j] = cur
                diagonal = old
        return dp[-1][-1]
