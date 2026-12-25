import sys

def matrixRotation(matrix, r):
    m, n = len(matrix), len(matrix[0])
    out = [row[:] for row in matrix]
    for layer in range(min(m, n) // 2):
        top, left = layer, layer
        bottom, right = m - 1 - layer, n - 1 - layer
        coords = []
        coords.extend((top, c) for c in range(left, right + 1))
        coords.extend((row, right) for row in range(top + 1, bottom + 1))
        coords.extend((bottom, c) for c in range(right - 1, left - 1, -1))
        coords.extend((row, left) for row in range(bottom - 1, top, -1))
        values = [matrix[i][j] for i, j in coords]
        shift = r % len(coords)
        for i, (row, col) in enumerate(coords):
            dst_row, dst_col = coords[(i - shift) % len(coords)]
            out[dst_row][dst_col] = values[i]
    for row in out:
        print(*row)

if __name__ == '__main__':
    m, n, r = map(int, sys.stdin.readline().split())
    matrix = [list(map(int, sys.stdin.readline().split())) for _ in range(m)]
    matrixRotation(matrix, r)
