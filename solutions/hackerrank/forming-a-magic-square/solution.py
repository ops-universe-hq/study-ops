def formingMagicSquare(square):
    base = [[8, 1, 6], [3, 5, 7], [4, 9, 2]]
    targets = []
    current = base
    for _ in range(4):
        targets.append(current)
        targets.append([row[::-1] for row in current])
        current = [list(row) for row in zip(*current[::-1])]
    return min(
        sum(abs(square[r][c] - target[r][c]) for r in range(3) for c in range(3))
        for target in targets
    )

if __name__ == '__main__':
    import os
    square = [list(map(int, input().split())) for _ in range(3)]
    result = formingMagicSquare(square)
    with open(os.environ['OUTPUT_PATH'], 'w') as f:
        f.write(str(result) + '\n')
