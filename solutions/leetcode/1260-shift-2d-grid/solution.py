class Solution:
    def shiftGrid(self, grid: list[list[int]], k: int) -> list[list[int]]:
        m = len(grid)
        n = len(grid[0])
        total_elements = m * n
        k = k % total_elements

        flat = []
        for r in range(m):
            for c in range(n):
                flat.append(grid[r][c])

        flat = flat[-k:] + flat[:-k]

        res = [[0] * n for _ in range(m)]
        idx = 0
        for r in range(m):
            for c in range(n):
                res[r][c] = flat[idx]
                idx += 1

        return res
