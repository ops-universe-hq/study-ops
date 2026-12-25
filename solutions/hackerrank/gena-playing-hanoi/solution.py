from collections import deque


def hanoi(posts):
    n = len(posts)
    start = 0
    for disk, rod in enumerate(posts):
        start |= (rod - 1) << (2 * disk)
    if start == 0:
        return 0

    state_count = 1 << (2 * n)
    visited = bytearray(state_count)
    visited[start] = 1
    queue = deque([start])
    moves = 0

    while queue:
        for _ in range(len(queue)):
            state = queue.popleft()
            tops = [-1, -1, -1, -1]
            for disk in range(n):
                rod = (state >> (2 * disk)) & 3
                if tops[rod] == -1:
                    tops[rod] = disk

            for source in range(4):
                disk = tops[source]
                if disk == -1:
                    continue
                for destination in range(4):
                    if destination == source:
                        continue
                    other = tops[destination]
                    if other != -1 and other < disk:
                        continue
                    next_state = state + ((destination - source) << (2 * disk))
                    if not visited[next_state]:
                        if next_state == 0:
                            return moves + 1
                        visited[next_state] = 1
                        queue.append(next_state)
        moves += 1

    return -1


if __name__ == '__main__':
    n = int(input())
    print(hanoi(list(map(int, input().split()))))
