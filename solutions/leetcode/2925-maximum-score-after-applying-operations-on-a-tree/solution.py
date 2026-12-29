class Solution:
    def maximumScoreAfterOperations(self, edges, values):
        graph = [[] for _ in values]
        for u,v in edges:
            graph[u].append(v)
            graph[v].append(u)
        order = [0]
        parent = [-1]*len(values)
        for u in order:
            for v in graph[u]:
                if v!=parent[u]:
                    parent[v] = u
                    order.append(v)
        keep = values[:]
        for u in reversed(order):
            children = sum(keep[v] for v in graph[u] if v!=parent[u])
            if children:
                keep[u] = min(keep[u],children)
        return sum(values)-keep[0]
