class Solution:
    def maxSumBST(self, root):
        best = 0
        def dfs(node):
            nonlocal best
            if not node:
                return float('inf'),-float('inf'),0
            a,b,s = dfs(node.left)
            c,d,t = dfs(node.right)
            if b<node.val<c:
                total = s+t+node.val
                best = max(best,total)
                return min(a,node.val),max(d,node.val),total
            return -float('inf'),float('inf'),0
        dfs(root)
        return best
