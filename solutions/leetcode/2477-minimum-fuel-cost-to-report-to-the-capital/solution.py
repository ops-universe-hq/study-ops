class Solution:
    def minimumFuelCost(self, roads, seats):
        n = len(roads)+1
        graph = [[] for _ in range(n)]
        for u,v in roads:
            graph[u].append(v)
            graph[v].append(u)
        parent = [-1]*n
        order = [0]
        for u in order:
            for v in graph[u]:
                if v!=parent[u]:
                    parent[v] = u
                    order.append(v)
        size = [1]*n
        fuel = 0
        for v in reversed(order[1:]):
            fuel += (size[v]+seats-1)//seats
            size[parent[v]] += size[v]
        return fuel
