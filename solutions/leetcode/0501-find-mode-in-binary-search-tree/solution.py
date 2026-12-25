class Solution:
    def findMode(self, root: Optional[TreeNode]) -> list[int]:
        from collections import Counter
        counts=Counter()
        def dfs(node):
            if node:counts[node.val]+=1;dfs(node.left);dfs(node.right)
        dfs(root);best=max(counts.values())
        return [x for x,c in counts.items() if c==best]
