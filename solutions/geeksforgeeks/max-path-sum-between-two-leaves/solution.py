class Solution:
    def maxPathSum(self, root):
        self.best = float('-inf')

        def dfs(node):
            if not node:
                return None
            if not node.left and not node.right:
                return node.data
            left = dfs(node.left) if node.left else None
            right = dfs(node.right) if node.right else None
            if left is not None and right is not None:
                self.best = max(self.best, left + node.data + right)
                return node.data + max(left, right)
            return node.data + (left if left is not None else right)

        dfs(root)
        return -1 if self.best == float('-inf') else self.best
