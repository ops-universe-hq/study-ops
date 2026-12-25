from collections import deque
import sys


def bfs(n, m, edges, s):
    graph = [[] for _ in range(n + 1)]
    for u, v in edges:
        graph[u].append(v)
        graph[v].append(u)

    distances = [-1] * (n + 1)
    distances[s] = 0
    queue = deque([s])
    while queue:
        node = queue.popleft()
        next_distance = distances[node] + 6
        for neighbor in graph[node]:
            if distances[neighbor] == -1:
                distances[neighbor] = next_distance
                queue.append(neighbor)
    return [distances[node] for node in range(1, n + 1) if node != s]


def solve(data):
    values = list(map(int, data.split()))
    if not values:
        return ""
    q = values[0]
    pos = 1
    answers = []
    for _ in range(q):
        n, m = values[pos], values[pos + 1]
        pos += 2
        edges = [tuple(values[pos + 2 * i:pos + 2 * i + 2]) for i in range(m)]
        pos += 2 * m
        s = values[pos]
        pos += 1
        answers.append(" ".join(map(str, bfs(n, m, edges, s))))
    return "\n".join(answers)


if __name__ == "__main__":
    print(solve(sys.stdin.buffer.read().decode()))
