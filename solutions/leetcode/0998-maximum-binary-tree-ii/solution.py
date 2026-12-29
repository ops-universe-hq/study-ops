class Solution:
    def insertIntoMaxTree(self,root,val):
        if not root or root.val<val: return TreeNode(val,root,None)
        root.right=self.insertIntoMaxTree(root.right,val)
        return root
