def surfaceArea(grid):
    rows, cols = len(grid), len(grid[0])
    area = 0
    for r in range(rows):
        for c in range(cols):
            height = grid[r][c]
            if height == 0:
                continue
            area += 2
            area += max(0, height - (grid[r - 1][c] if r else 0))
            area += max(0, height - (grid[r + 1][c] if r + 1 < rows else 0))
            area += max(0, height - (grid[r][c - 1] if c else 0))
            area += max(0, height - (grid[r][c + 1] if c + 1 < cols else 0))
    return area

if __name__ == "__main__":
    rows, cols = map(int, input().split())
    grid = [list(map(int, input().split())) for _ in range(rows)]
    print(surfaceArea(grid))
