def cutTheTree(data, edges):
    n = len(data)
    graph = [[] for _ in range(n)]
    for a, b in edges:
        graph[a - 1].append(b - 1)
        graph[b - 1].append(a - 1)

    parent = [-1] * n
    order = [0]
    parent[0] = 0
    for node in order:
        for neighbor in graph[node]:
            if parent[neighbor] == -1:
                parent[neighbor] = node
                order.append(neighbor)

    subtree = data[:]
    for node in reversed(order[1:]):
        subtree[parent[node]] += subtree[node]
    total = subtree[0]
    return min(abs(total - 2 * subtree[node]) for node in order[1:])


if __name__ == '__main__':
    n = int(input().strip())
    data = list(map(int, input().rstrip().split()))
    edges = [list(map(int, input().rstrip().split())) for _ in range(n - 1)]
    print(cutTheTree(data, edges))
