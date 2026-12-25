import os


def queensAttack(n, k, r_q, c_q, obstacles):
    distances = {
        (1, 0): n - r_q,
        (-1, 0): r_q - 1,
        (0, 1): n - c_q,
        (0, -1): c_q - 1,
        (1, 1): min(n - r_q, n - c_q),
        (1, -1): min(n - r_q, c_q - 1),
        (-1, 1): min(r_q - 1, n - c_q),
        (-1, -1): min(r_q - 1, c_q - 1),
    }

    for row, col in obstacles:
        dr, dc = row - r_q, col - c_q
        direction = (0, 0)
        if dc == 0 and dr:
            direction = (1 if dr > 0 else -1, 0)
        elif dr == 0 and dc:
            direction = (0, 1 if dc > 0 else -1)
        elif abs(dr) == abs(dc):
            direction = (1 if dr > 0 else -1, 1 if dc > 0 else -1)
        if direction in distances:
            distances[direction] = min(distances[direction], max(abs(dr), abs(dc)) - 1)

    return sum(distances.values())


if __name__ == '__main__':
    first = list(map(int, input().split()))
    n, k = first
    r_q, c_q = map(int, input().split())
    obstacles = [list(map(int, input().split())) for _ in range(k)]
    result = queensAttack(n, k, r_q, c_q, obstacles)
    with open(os.environ.get('OUTPUT_PATH', '/dev/stdout'), 'w') as fptr:
        fptr.write(str(result) + '\n')
