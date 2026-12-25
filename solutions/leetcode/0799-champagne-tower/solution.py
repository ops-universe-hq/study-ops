class Solution:
    def champagneTower(self, poured: int, query_row: int, query_glass: int) -> float:
        dp = [[0.0] * k for k in range(1, 102)]
        dp[0][0] = float(poured)

        for r in range(query_row + 1):
            for c in range(r + 1):
                if dp[r][c] > 1.0:
                    excess = (dp[r][c] - 1.0) / 2.0
                    dp[r][c] = 1.0
                    dp[r + 1][c] += excess
                    dp[r + 1][c + 1] += excess

        return min(1.0, dp[query_row][query_glass])
