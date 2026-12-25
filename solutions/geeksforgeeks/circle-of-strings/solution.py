from collections import defaultdict

class Solution:
    def isCircle(self, arr):
        graph = defaultdict(list)
        in_degree = defaultdict(int)
        out_degree = defaultdict(int)
        chars = set()

        for s in arr:
            u = s[0]
            v = s[-1]
            graph[u].append(v)
            out_degree[u] += 1
            in_degree[v] += 1
            chars.add(u)
            chars.add(v)

        for c in chars:
            if in_degree[c] != out_degree[c]:
                return 0

        start = arr[0][0]
        visited = set()

        def dfs(u):
            visited.add(u)
            for v in graph[u]:
                if v not in visited:
                    dfs(v)

        dfs(start)

        for c in chars:
            if out_degree[c] > 0 and c not in visited:
                return 0

        return 1
