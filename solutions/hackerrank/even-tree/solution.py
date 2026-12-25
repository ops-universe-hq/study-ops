def evenForest(t_nodes, t_edges, t_from, t_to):
    graph = [[] for _ in range(t_nodes + 1)]
    for a, b in zip(t_from, t_to):
        graph[a].append(b)
        graph[b].append(a)
    parent = [0] * (t_nodes + 1)
    order = [1]
    parent[1] = -1
    for node in order:
        for neighbor in graph[node]:
            if neighbor != parent[node]:
                parent[neighbor] = node
                order.append(neighbor)
    subtree = [1] * (t_nodes + 1)
    cuts = 0
    for node in reversed(order[1:]):
        if subtree[node] % 2 == 0:
            cuts += 1
        else:
            subtree[parent[node]] += subtree[node]
    return cuts


if __name__ == '__main__':
    t_nodes, t_edges = map(int, input().rstrip().split())
    t_from, t_to = [], []
    for _ in range(t_edges):
        a, b = map(int, input().rstrip().split())
        t_from.append(a)
        t_to.append(b)
    print(evenForest(t_nodes, t_edges, t_from, t_to))
