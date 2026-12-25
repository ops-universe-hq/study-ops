class Solution:
    def distinctSubseqII(self, s: str) -> int:
        MOD = 10**9 + 7
        dp = {}
        total = 0

        for char in s:
            new_total = (total + 1 - dp.get(char, 0)) % MOD
            dp[char] = (total + 1) % MOD
            total = (new_total + dp[char] - 1) % MOD # wait, let's trace properly

        # Let's use a simpler and standard DP
        # dp[i] = number of distinct subsequences using first i characters of s
        # last[c] = last occurrence of character c

        last = {}
        total = 0
        for char in s:
            prev = total
            total = (total * 2 + 1 - last.get(char, 0)) % MOD
            last[char] = (prev + 1) % MOD

        return total
