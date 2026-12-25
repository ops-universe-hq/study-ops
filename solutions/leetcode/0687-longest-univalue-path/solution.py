class Solution:
    def longestUnivaluePath(self, root):
        best=0
        def visit(u):
            nonlocal best
            if not u: return 0
            a,b=visit(u.left),visit(u.right)
            a=a+1 if u.left and u.left.val==u.val else 0
            b=b+1 if u.right and u.right.val==u.val else 0
            best=max(best,a+b)
            return max(a,b)
        visit(root)
        return best
