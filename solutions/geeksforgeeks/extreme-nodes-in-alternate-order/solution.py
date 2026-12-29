class Solution:
    def extremeNodes(self, root):
        level = [root] if root else []
        out = []
        while level:
            out.append(level[0 if len(out) % 2 else -1].data)
            level = [c for n in level for c in (n.left, n.right) if c]
        return out
