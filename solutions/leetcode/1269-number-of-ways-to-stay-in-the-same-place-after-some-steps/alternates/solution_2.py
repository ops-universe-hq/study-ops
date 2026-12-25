class Solution:
    def numWays(self, steps: int, arrLen: int) -> int:
        MOD = 10**9 + 7
        max_pos = min(steps // 2 + 1, arrLen)
        dp = [0] * max_pos
        dp[0] = 1

        for _ in range(steps):
            new_dp = [0] * max_pos
            for i in range(max_pos):
                ans = dp[i]
                if i > 0:
                    ans = (ans + dp[i - 1]) % MOD
                if i < max_pos - 1:
                    ans = (ans + dp[i + 1]) % MOD
                new_dp[i] = ans
            dp = new_dp

        return dp[0]
