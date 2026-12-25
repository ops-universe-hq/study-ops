class Solution:
    def canMerge(self, trees):
        roots = {t.val:t for t in trees}
        leaves = {x.val for t in trees for x in (t.left,t.right) if x}
        candidates = roots.keys()-leaves
        if len(candidates)!=1:
            return None
        root = roots.pop(candidates.pop())
        stack = [(root,-float('inf'),float('inf'))]
        while stack:
            t,l,r = stack.pop()
            if not l<t.val<r:
                return None
            if not t.left and not t.right and t.val in roots:
                node = roots.pop(t.val)
                t.left,t.right = node.left,node.right
            if t.left:
                stack.append((t.left,l,t.val))
            if t.right:
                stack.append((t.right,t.val,r))
        return None if roots else root
