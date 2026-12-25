class Solution:

    def numberOfStableArrays(self, zero: int, one: int, limit: int) -> int:
        MOD = 10**9 + 7

        # dp[i][j][0] : number of stable arrays with i zeros and j ones, ending with 0
        # dp[i][j][1] : number of stable arrays with i zeros and j ones, ending with 1
        dp = [[[0, 0] for _ in range(one + 1)] for _ in range(zero + 1)]

        for i in range(1, min(zero, limit) + 1):
            dp[i][0][0] = 1
        for j in range(1, min(one, limit) + 1):
            dp[0][j][1] = 1

        for i in range(1, zero + 1):
            for j in range(1, one + 1):
                # Ending with 0
                # dp[i][j][0] = sum(dp[i-k][j][1] for k in 1..limit)
                # We can optimize this using prefix sums or rolling window sums
                # dp[i][j][0] = (dp[i-1][j][0] + dp[i-1][j][1] - (dp[i-limit-1][j][1] if i > limit else 0)) % MOD
                res0 = dp[i - 1][j][0] + dp[i - 1][j][1]
                if i > limit:
                    res0 -= dp[i - limit - 1][j][1]
                dp[i][j][0] = res0 % MOD

                # Ending with 1
                res1 = dp[i][j - 1][0] + dp[i][j - 1][1]
                if j > limit:
                    res1 -= dp[i][j - limit - 1][0]
                dp[i][j][1] = res1 % MOD

        return (dp[zero][one][0] + dp[zero][one][1]) % MOD
