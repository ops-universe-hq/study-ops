class Solution:
    def cherryPickup(self, grid: list[list[int]]) -> int:
        rows, cols = len(grid), len(grid[0])

        # dp[j1][j2] stores the max cherries collected when robot 1 is at column j1
        # and robot 2 is at column j2 at the current row.
        dp = [[-1] * cols for _ in range(cols)]

        # Base case for the first row
        dp[0][cols - 1] = grid[0][0] + (grid[0][cols - 1] if cols - 1 != 0 else 0)

        for i in range(1, rows):
            next_dp = [[-1] * cols for _ in range(cols)]
            for j1 in range(cols):
                for j2 in range(cols):
                    if dp[j1][j2] == -1:
                        continue

                    # Try all 9 combinations of movements for both robots
                    for d1 in (-1, 0, 1):
                        for d2 in (-1, 0, 1):
                            nj1, nj2 = j1 + d1, j2 + d2

                            if 0 <= nj1 < cols and 0 <= nj2 < cols:
                                cherries = grid[i][nj1]
                                if nj1 != nj2:
                                    cherries += grid[i][nj2]

                                next_dp[nj1][nj2] = max(
                                    next_dp[nj1][nj2],
                                    dp[j1][j2] + cherries
                                )
            dp = next_dp

        return max(max(row) for row in dp)
