import collections

class Solution:
    def getAncestors(self, n: int, edges: list[list[int]]) -> list[list[int]]:
        adj = collections.defaultdict(list)
        indegree = [0] * n
        for u, v in edges:
            adj[u].append(v)
            indegree[v] += 1

        queue = collections.deque([i for i in range(n) if indegree[i] == 0])
        ancestors = [set() for _ in range(n)]

        while queue:
            curr = queue.popleft()
            for neighbor in adj[curr]:
                ancestors[neighbor].add(curr)
                ancestors[neighbor].update(ancestors[curr])
                indegree[neighbor] -= 1
                if indegree[neighbor] == 0:
                    queue.append(neighbor)

        return [sorted(list(ancestors[i])) for i in range(n)]
