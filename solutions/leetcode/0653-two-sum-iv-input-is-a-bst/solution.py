class Solution:
    def findTarget(self, root, k):
        seen = set()
        stack = [root]
        while stack:
            x = stack.pop()
            if x:
                if k-x.val in seen:
                    return True
                seen.add(x.val)
                stack.extend((x.left,x.right))
        return False
