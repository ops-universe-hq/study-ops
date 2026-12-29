class Solution:
    def reverseOddLevels(self, root):
        def visit(a,b,odd):
            if not a:
                return
            if odd:
                a.val,b.val = b.val,a.val
            visit(a.left,b.right,not odd)
            visit(a.right,b.left,not odd)
        visit(root.left,root.right,True)
        return root
