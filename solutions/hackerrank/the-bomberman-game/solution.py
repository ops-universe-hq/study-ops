import os


def bomberMan(n, grid):
    rows, cols = len(grid), len(grid[0])
    full = ['O' * cols for _ in range(rows)]
    if n == 1:
        return grid
    if n % 2 == 0:
        return full

    def detonate(bombs):
        result = [['O'] * cols for _ in range(rows)]
        for r in range(rows):
            for c in range(cols):
                if bombs[r][c] == 'O':
                    result[r][c] = '.'
                    for nr, nc in ((r - 1, c), (r + 1, c), (r, c - 1), (r, c + 1)):
                        if 0 <= nr < rows and 0 <= nc < cols:
                            result[nr][nc] = '.'
        return [''.join(row) for row in result]

    first = detonate(grid)
    if n % 4 == 3:
        return first
    return detonate(first)


if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')
    r, c, n = map(int, input().rstrip().split())
    grid = [input().rstrip() for _ in range(r)]
    result = bomberMan(n, grid)
    fptr.write('\n'.join(result))
    fptr.write('\n')
    fptr.close()
