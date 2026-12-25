import heapq

def getCost(g_nodes, g_from, g_to, g_weight):
    graph = [[] for _ in range(g_nodes + 1)]
    for a, b, weight in zip(g_from, g_to, g_weight):
        graph[a].append((b, weight))
        graph[b].append((a, weight))

    best = [float("inf")] * (g_nodes + 1)
    best[1] = 0
    queue = [(0, 1)]
    while queue:
        cost, node = heapq.heappop(queue)
        if cost != best[node]:
            continue
        if node == g_nodes:
            return cost
        for neighbor, weight in graph[node]:
            candidate = max(cost, weight)
            if candidate < best[neighbor]:
                best[neighbor] = candidate
                heapq.heappush(queue, (candidate, neighbor))
    return "NO PATH EXISTS"

if __name__ == "__main__":
    g_nodes, g_edges = map(int, input().rstrip().split())
    g_from = [0] * g_edges
    g_to = [0] * g_edges
    g_weight = [0] * g_edges
    for i in range(g_edges):
        g_from[i], g_to[i], g_weight[i] = map(int, input().rstrip().split())
    print(getCost(g_nodes, g_from, g_to, g_weight))
