class Solution:
    def addOneRow(self,root,val,depth):
        if depth==1: return TreeNode(val,root,None)
        level=[root]
        for _ in range(depth-2):
            level=[y for x in level for y in (x.left,x.right) if y]
        for x in level:
            x.left=TreeNode(val,x.left,None)
            x.right=TreeNode(val,None,x.right)
        return root
