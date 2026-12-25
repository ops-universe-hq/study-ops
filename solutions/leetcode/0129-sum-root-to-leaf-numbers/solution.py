class Solution:
    def sumNumbers(self,root):
        def visit(node,n):
            if not node: return 0
            n=10*n+node.val
            if not node.left and not node.right: return n
            return visit(node.left,n)+visit(node.right,n)
        return visit(root,0)
