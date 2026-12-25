class Solution:
    def diameterOfBinaryTree(self, root):
        best=0
        def depth(u):
            nonlocal best
            if not u: return 0
            l,r=depth(u.left),depth(u.right)
            best=max(best,l+r)
            return 1+max(l,r)
        depth(root)
        return best
