class Solution:
    def countSCC(self, adj):
        n = len(adj)
        reverse = [[] for _ in range(n)]
        for node in range(n):
            for neighbor in adj[node]:
                reverse[neighbor].append(node)

        visited = [False] * n
        order = []
        for start in range(n):
            if visited[start]:
                continue
            visited[start] = True
            stack = [(start, iter(adj[start]))]
            while stack:
                node, children = stack[-1]
                try:
                    neighbor = next(children)
                except StopIteration:
                    order.append(node)
                    stack.pop()
                    continue
                if not visited[neighbor]:
                    visited[neighbor] = True
                    stack.append((neighbor, iter(adj[neighbor])))

        visited = [False] * n
        components = 0
        for start in reversed(order):
            if visited[start]:
                continue
            components += 1
            visited[start] = True
            stack = [start]
            while stack:
                node = stack.pop()
                for neighbor in reverse[node]:
                    if not visited[neighbor]:
                        visited[neighbor] = True
                        stack.append(neighbor)
        return components
