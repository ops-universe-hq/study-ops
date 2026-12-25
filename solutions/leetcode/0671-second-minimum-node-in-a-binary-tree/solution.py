class Solution:
    def findSecondMinimumValue(self, root):
        best = float('inf')
        stack = [root]
        while stack:
            node = stack.pop()
            if node.val > root.val:
                best = min(best, node.val)
            elif node.left:
                stack.extend((node.left, node.right))
        return -1 if best == float('inf') else best
