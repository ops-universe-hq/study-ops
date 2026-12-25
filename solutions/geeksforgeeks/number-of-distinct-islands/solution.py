class Solution:
    def distinctIslands(self, grid):
        n, m = len(grid), len(grid[0])
        visited = [[False] * m for _ in range(n)]
        shapes = set()
        directions = ((1, 0), (-1, 0), (0, 1), (0, -1))

        for r in range(n):
            for c in range(m):
                if grid[r][c] != 'L' or visited[r][c]:
                    continue
                visited[r][c] = True
                stack = [(r, c)]
                shape = []
                while stack:
                    x, y = stack.pop()
                    shape.append((x - r, y - c))
                    for dx, dy in directions:
                        nx, ny = x + dx, y + dy
                        if (0 <= nx < n and 0 <= ny < m and grid[nx][ny] == 'L'
                                and not visited[nx][ny]):
                            visited[nx][ny] = True
                            stack.append((nx, ny))
                shapes.add(tuple(sorted(shape)))
        return len(shapes)
