class Solution:
    def pruneTree(self,root):
        if not root: return None
        root.left=self.pruneTree(root.left)
        root.right=self.pruneTree(root.right)
        if root.val or root.left or root.right: return root
        return None
