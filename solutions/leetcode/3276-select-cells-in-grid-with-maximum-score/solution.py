from typing import List

class Solution:
    def maxScore(self, grid: List[List[int]]) -> int:
        value_to_rows = {}
        for r in range(len(grid)):
            for c in range(len(grid[0])):
                val = grid[r][c]
                if val not in value_to_rows:
                    value_to_rows[val] = set()
                value_to_rows[val].add(r)

        unique_values = sorted(value_to_rows.keys(), reverse=True)

        memo = {}

        def dfs(val_idx, mask):
            if val_idx == len(unique_values):
                return 0
            state = (val_idx, mask)
            if state in memo:
                return memo[state]

            # Option 1: Do not pick any cell with value unique_values[val_idx]
            res = dfs(val_idx + 1, mask)

            # Option 2: Pick one cell with value unique_values[val_idx] from a row not yet used
            val = unique_values[val_idx]
            for r in value_to_rows[val]:
                if not (mask & (1 << r)):
                    res = max(res, val + dfs(val_idx + 1, mask | (1 << r)))

            memo[state] = res
            return res

        return dfs(0, 0)
