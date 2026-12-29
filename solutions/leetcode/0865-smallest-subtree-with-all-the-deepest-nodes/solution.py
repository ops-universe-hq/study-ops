class Solution:
    def subtreeWithAllDeepest(self,root):
        def solve(node):
            if not node: return 0,None
            l,a=solve(node.left)
            r,b=solve(node.right)
            if l==r: return l+1,node
            if l>r: return l+1,a
            return r+1,b
        return solve(root)[1]
