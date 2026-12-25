class Solution:
    def rob(self,root):
        def dfs(node):
            if not node: return 0,0
            a,b=dfs(node.left)
            c,d=dfs(node.right)
            return node.val+b+d,max(a,b)+max(c,d)
        return max(dfs(root))
