class Solution:
    def minInsertions(self, s: str) -> int:
        n = len(s)
        rev = s[::-1]

        # Find the length of the Longest Palindromic Subsequence
        # which is the Longest Common Subsequence between s and its reverse.
        dp = [0] * (n + 1)
        for char1 in s:
            next_dp = [0] * (n + 1)
            for j, char2 in enumerate(rev):
                if char1 == char2:
                    next_dp[j + 1] = dp[j] + 1
                else:
                    next_dp[j + 1] = max(dp[j + 1], next_dp[j])
            dp = next_dp

        lps = dp[n]
        return n - lps
