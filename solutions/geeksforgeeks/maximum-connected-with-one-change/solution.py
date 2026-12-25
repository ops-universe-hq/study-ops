class Solution:
    def maxConnection(self, grid):
        n = len(grid)
        component = [[-1] * n for _ in range(n)]
        sizes = []
        best = 0
        directions = ((1, 0), (-1, 0), (0, 1), (0, -1))

        for r in range(n):
            for c in range(n):
                if grid[r][c] == 1 and component[r][c] == -1:
                    cid = len(sizes)
                    component[r][c] = cid
                    stack = [(r, c)]
                    size = 0
                    while stack:
                        x, y = stack.pop()
                        size += 1
                        for dx, dy in directions:
                            nx, ny = x + dx, y + dy
                            if (0 <= nx < n and 0 <= ny < n and grid[nx][ny] == 1
                                    and component[nx][ny] == -1):
                                component[nx][ny] = cid
                                stack.append((nx, ny))
                    sizes.append(size)
                    best = max(best, size)

        has_zero = False
        for r in range(n):
            for c in range(n):
                if grid[r][c] == 0:
                    has_zero = True
                    neighbors = set()
                    for dx, dy in directions:
                        nr, nc = r + dx, c + dy
                        if 0 <= nr < n and 0 <= nc < n:
                            cid = component[nr][nc]
                            if cid != -1:
                                neighbors.add(cid)
                    best = max(best, 1 + sum(sizes[cid] for cid in neighbors))
        return best if has_zero else n * n
