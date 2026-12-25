class Solution:
    def minCameraCover(self, root: Optional[TreeNode]) -> int:
        ans=0
        def dfs(node):
            nonlocal ans
            if node is None:return 2
            left=dfs(node.left);right=dfs(node.right)
            if left==0 or right==0:
                ans+=1;return 1
            if left==1 or right==1:return 2
            return 0
        if dfs(root)==0:ans+=1
        return ans
