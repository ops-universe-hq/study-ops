class DSU:
    def __init__(self, n):
        self.parent = list(range(n + 1))
        self.component_count = n

    def find(self, i):
        if self.parent[i] == i:
            return i
        self.parent[i] = self.find(self.parent[i])
        return self.parent[i]

    def union(self, i, j):
        root_i = self.find(i)
        root_j = self.find(j)
        if root_i != root_j:
            self.parent[root_i] = root_j
            self.component_count -= 1
            return True
        return False

class Solution:
    def maxNumEdgesToRemove(self, n: int, edges: list[list[int]]) -> int:
        alice = DSU(n)
        bob = DSU(n)

        edges.sort(key=lambda x: -x[0])

        edges_used = 0

        for t, u, v in edges:
            if t == 3:
                a_added = alice.union(u, v)
                b_added = bob.union(u, v)
                if a_added or b_added:
                    edges_used += 1
            elif t == 1:
                if alice.union(u, v):
                    edges_used += 1
            elif t == 2:
                if bob.union(u, v):
                    edges_used += 1

        if alice.component_count > 1 or bob.component_count > 1:
            return -1

        return len(edges) - edges_used
