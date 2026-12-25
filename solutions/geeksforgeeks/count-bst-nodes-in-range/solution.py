class Node:
    def __init__(self, val):
        self.right = None
        self.data = val
        self.left = None

class Solution:
    def getCount(self, root: 'Node', l: int, h: int) -> int:
        if root is None:
            return 0

        if root.data < l:
            return self.getCount(root.right, l, h)
        elif root.data > h:
            return self.getCount(root.left, l, h)
        else:
            return 1 + self.getCount(root.left, l, h) + self.getCount(root.right, l, h)
