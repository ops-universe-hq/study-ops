class Solution:
    def areCousins(self, root, a, b):
        level = [(root, None)] if root else []
        while level:
            parents = [p for node, p in level if node.data in (a, b)]
            if parents:
                return len(parents) == 2 and parents[0] is not parents[1]
            level = [(c, n) for n, _ in level for c in (n.left, n.right) if c]
        return False
