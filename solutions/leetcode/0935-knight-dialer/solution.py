class Solution:
    def knightDialer(self, n: int) -> int:
        MOD = 10**9 + 7

        # Moves from each digit on the keypad
        moves = [
            [4, 6],     # 0
            [6, 8],     # 1
            [7, 9],     # 2
            [4, 8],     # 3
            [0, 3, 9],  # 4
            [],         # 5
            [0, 1, 7],  # 6
            [2, 6],     # 7
            [1, 3],     # 8
            [2, 4]      # 9
        ]

        # Initialize counts for paths of length 1
        dp = [1] * 10

        for _ in range(n - 1):
            new_dp = [0] * 10
            for i in range(10):
                for nxt in moves[i]:
                    new_dp[nxt] = (new_dp[nxt] + dp[i]) % MOD
            dp = new_dp

        return sum(dp) % MOD
