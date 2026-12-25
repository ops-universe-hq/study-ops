class Solution:
    def averageOfLevels(self, root):
        nodes = [root]
        out = []
        while nodes:
            out.append(sum(n.val for n in nodes)/len(nodes))
            nodes = [c for n in nodes for c in (n.left,n.right) if c]
        return out
