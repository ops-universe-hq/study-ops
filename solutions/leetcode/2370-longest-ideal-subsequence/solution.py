class Solution:
    def longestIdealString(self, s, k):
        dp = [0]*26
        for ch in s:
            i = ord(ch)-97
            dp[i] = 1+max(dp[max(0,i-k):i+k+1])
        return max(dp)
