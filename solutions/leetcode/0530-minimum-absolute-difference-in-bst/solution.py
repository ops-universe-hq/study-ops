class Solution:
    def getMinimumDifference(self, root):
        prev = float('-inf')
        best = float('inf')
        stack = []
        while stack or root:
            while root:
                stack.append(root)
                root = root.left
            root = stack.pop()
            best = min(best,root.val-prev)
            prev = root.val
            root = root.right
        return best
