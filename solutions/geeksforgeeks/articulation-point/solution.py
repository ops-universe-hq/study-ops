class Solution:
    def articulationPoints(self, V: int, edges: list[list[int]]) -> list[int]:
        graph = [[] for _ in range(V)]
        for eid, (u, v) in enumerate(edges):
            graph[u].append((v, eid))
            graph[v].append((u, eid))
        tin = [-1] * V
        low = [0] * V
        parent = [-1] * V
        parent_edge = [-1] * V
        children = [0] * V
        cut = [False] * V
        timer = 0
        for start in range(V):
            if tin[start] != -1:
                continue
            tin[start] = low[start] = timer
            timer += 1
            stack = [[start, 0]]
            while stack:
                u, i = stack[-1]
                if i < len(graph[u]):
                    v, eid = graph[u][i]
                    stack[-1][1] += 1
                    if eid == parent_edge[u]:
                        continue
                    if tin[v] == -1:
                        parent[v] = u
                        parent_edge[v] = eid
                        children[u] += 1
                        tin[v] = low[v] = timer
                        timer += 1
                        stack.append([v, 0])
                    else:
                        low[u] = min(low[u], tin[v])
                else:
                    stack.pop()
                    p = parent[u]
                    if p != -1:
                        low[p] = min(low[p], low[u])
                        if parent[p] != -1 and low[u] >= tin[p]:
                            cut[p] = True
                    elif children[u] > 1:
                        cut[u] = True
        result = [i for i, is_cut in enumerate(cut) if is_cut]
        return result if result else [-1]
