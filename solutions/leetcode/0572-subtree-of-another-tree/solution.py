class Solution:
    def isSubtree(self, root, subRoot):
        def same(a,b):
            if not a or not b:
                return a is b
            return a.val==b.val and same(a.left,b.left) and same(a.right,b.right)
        return bool(root) and (same(root,subRoot) or self.isSubtree(root.left,subRoot) or self.isSubtree(root.right,subRoot))
