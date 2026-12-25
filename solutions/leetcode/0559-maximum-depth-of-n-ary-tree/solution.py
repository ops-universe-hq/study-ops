class Solution:
    def maxDepth(self, root):
        if not root:
            return 0
        level = [root]
        depth = 0
        while level:
            depth += 1
            level = [child for node in level for child in node.children]
        return depth
