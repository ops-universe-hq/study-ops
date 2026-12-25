class Solution:
    def distributeCoins(self, root: Optional[TreeNode]) -> int:
        ans=0
        def dfs(node):
            nonlocal ans
            if not node:return 0
            l=dfs(node.left);r=dfs(node.right)
            ans+=abs(l)+abs(r)
            return node.val+l+r-1
        dfs(root);return ans
