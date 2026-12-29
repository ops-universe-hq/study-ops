class Solution:
    def reachableNodes(self, n, edges, restricted):
        graph = [[] for _ in range(n)]
        for a,b in edges:
            graph[a].append(b)
            graph[b].append(a)
        seen = set(restricted)
        seen.add(0)
        stack = [0]
        while stack:
            for v in graph[stack.pop()]:
                if v not in seen:
                    stack.append(v)
                    seen.add(v)
        return len(seen)-len(restricted)
