import os
from collections import deque


def quickestWayUp(ladders, snakes):
    jump = dict(ladders + snakes)
    distance = [-1] * 101
    distance[1] = 0
    queue = deque([1])

    while queue:
        square = queue.popleft()
        if square == 100:
            return distance[square]
        for roll in range(1, 7):
            landing = square + roll
            if landing > 100:
                continue
            destination = jump.get(landing, landing)
            if distance[destination] == -1:
                distance[destination] = distance[square] + 1
                queue.append(destination)
    return -1


if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')
    tests = int(input().strip())
    for _ in range(tests):
        ladder_count = int(input().strip())
        ladders = [list(map(int, input().split())) for _ in range(ladder_count)]
        snake_count = int(input().strip())
        snakes = [list(map(int, input().split())) for _ in range(snake_count)]
        fptr.write(str(quickestWayUp(ladders, snakes)) + '\n')
    fptr.close()
