import os

def connectedCell(matrix):
    rows, cols = len(matrix), len(matrix[0])
    largest = 0
    for r in range(rows):
        for c in range(cols):
            if matrix[r][c] != 1:
                continue
            matrix[r][c] = 0
            stack = [(r, c)]
            size = 0
            while stack:
                x, y = stack.pop()
                size += 1
                for dx in (-1, 0, 1):
                    for dy in (-1, 0, 1):
                        if dx == 0 and dy == 0:
                            continue
                        nx, ny = x + dx, y + dy
                        if 0 <= nx < rows and 0 <= ny < cols and matrix[nx][ny] == 1:
                            matrix[nx][ny] = 0
                            stack.append((nx, ny))
            largest = max(largest, size)
    return largest

if __name__ == "__main__":
    n = int(input().strip())
    m = int(input().strip())
    matrix = [list(map(int, input().split())) for _ in range(n)]
    with open(os.environ["OUTPUT_PATH"], "w") as fptr:
        fptr.write(str(connectedCell(matrix)) + "\n")
