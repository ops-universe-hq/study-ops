class Solution:
    def removeLeafNodes(self,root,target):
        if not root: return None
        root.left=self.removeLeafNodes(root.left,target)
        root.right=self.removeLeafNodes(root.right,target)
        if root.val==target and not root.left and not root.right: return None
        return root
