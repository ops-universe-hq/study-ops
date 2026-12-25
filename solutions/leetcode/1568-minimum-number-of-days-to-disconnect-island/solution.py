class Solution:
    def minDays(self, grid: list[list[int]]) -> int:
        m, n = len(grid), len(grid[0])

        def count_islands():
            visited = set()
            count = 0
            for r in range(m):
                for c in range(n):
                    if grid[r][c] == 1 and (r, c) not in visited:
                        count += 1
                        if count > 1:
                            return count
                        # BFS/DFS
                        stack = [(r, c)]
                        visited.add((r, c))
                        while stack:
                            cr, cc = stack.pop()
                            for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
                                nr, nc = cr + dr, cc + dc
                                if 0 <= nr < m and 0 <= nc < n and grid[nr][nc] == 1 and (nr, nc) not in visited:
                                    visited.add((nr, nc))
                                    stack.append((nr, nc))
            return count

        # If already disconnected (0 islands or > 1 island)
        if count_islands() != 1:
            return 0

        # Try removing 1 land
        for r in range(m):
            for c in range(n):
                if grid[r][c] == 1:
                    grid[r][c] = 0
                    if count_islands() != 1:
                        grid[r][c] = 1
                        return 1
                    grid[r][c] = 1

        # If removing 1 land is not enough, it takes at most 2 days
        return 2
