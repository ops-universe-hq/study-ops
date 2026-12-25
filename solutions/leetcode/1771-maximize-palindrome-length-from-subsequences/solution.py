class Solution:
    def longestPalindrome(self, word1, word2):
        s = word1+word2
        n = len(s)
        dp = [0]*n
        ans = 0
        for i in reversed(range(n)):
            old = 0
            dp[i] = 1
            for j in range(i+1,n):
                prev = dp[j]
                if s[i]==s[j]:
                    dp[j] = old+2
                    if i<len(word1)<=j:
                        ans = max(ans,dp[j])
                else:
                    dp[j] = max(dp[j],dp[j-1])
                old = prev
        return ans
