class Solution:
    def findTilt(self, root):
        tilt = 0
        def total(node):
            nonlocal tilt
            if not node:
                return 0
            l,r = total(node.left),total(node.right)
            tilt += abs(l-r)
            return node.val+l+r
        total(root)
        return tilt
