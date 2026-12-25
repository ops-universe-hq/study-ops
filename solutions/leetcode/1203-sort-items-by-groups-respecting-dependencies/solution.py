class Solution:
    def sortItems(self, n, m, group, beforeItems):
        for i,g in enumerate(group):
            if g<0:
                group[i] = m
                m += 1
        items = [[] for _ in range(n)]
        groups = [[] for _ in range(m)]
        for i,prior in enumerate(beforeItems):
            for j in prior:
                if group[i]==group[j]:
                    items[j].append(i)
                else:
                    groups[group[j]].append(group[i])
        def topo(graph):
            deg = [0]*len(graph)
            for row in graph:
                for x in row:
                    deg[x] += 1
            q = [i for i,d in enumerate(deg) if not d]
            for i in q:
                for j in graph[i]:
                    deg[j] -= 1
                    if not deg[j]:
                        q.append(j)
            return q if len(q)==len(graph) else []
        blocks = [[] for _ in groups]
        for x in topo(items):
            blocks[group[x]].append(x)
        return [x for g in topo(groups) for x in blocks[g]]
