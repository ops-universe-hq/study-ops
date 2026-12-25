class Solution:
    def findFrequentTreeSum(self, root: Optional[TreeNode]) -> list[int]:
        from collections import Counter
        counts=Counter()
        def dfs(node):
            if not node:return 0
            s=node.val+dfs(node.left)+dfs(node.right);counts[s]+=1;return s
        dfs(root);best=max(counts.values())
        return [x for x,c in counts.items() if c==best]
