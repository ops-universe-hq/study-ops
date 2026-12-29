class Solution:
    def replaceValueInTree(self, root):
        root.val = 0
        level = [root]
        while level:
            children = [v for u in level for v in (u.left,u.right) if v]
            total = sum(v.val for v in children)
            for u in level:
                siblings = sum(v.val for v in (u.left,u.right) if v)
                for v in (u.left,u.right):
                    if v:
                        v.val = total-siblings
            level = children
        return root
