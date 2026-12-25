class Solution:
    def stoneGameIII(self, stoneValue: list[int]) -> str:
        n = len(stoneValue)
        # dp[i] represents the maximum score difference (my score - opponent's score)
        # starting from stone i to the end.
        dp = [0] * (n + 1)

        for i in range(n - 1, -1, -1):
            max_diff = -float('inf')
            current_sum = 0
            for k in range(1, 4):
                if i + k - 1 < n:
                    current_sum += stoneValue[i + k - 1]
                    max_diff = max(max_diff, current_sum - dp[i + k])
            dp[i] = max_diff

        if dp[0] > 0:
            return "Alice"
        elif dp[0] < 0:
            return "Bob"
        else:
            return "Tie"
