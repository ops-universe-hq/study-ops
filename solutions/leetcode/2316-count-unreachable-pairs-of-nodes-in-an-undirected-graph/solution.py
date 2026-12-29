class Solution:
    def countPairs(self, n, edges):
        graph = [[] for _ in range(n)]
        for a,b in edges:
            graph[a].append(b)
            graph[b].append(a)
        seen = [False]*n
        remaining = n
        total = 0
        for i in range(n):
            if seen[i]:
                continue
            stack = [i]
            seen[i] = True
            size = 0
            while stack:
                size += 1
                for v in graph[stack.pop()]:
                    if not seen[v]:
                        stack.append(v)
                        seen[v] = True
            remaining -= size
            total += size*remaining
        return total
