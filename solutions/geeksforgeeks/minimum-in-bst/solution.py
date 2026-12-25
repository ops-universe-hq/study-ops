class Node:
    def __init__(self, val):
        self.data = val
        self.left = None
        self.right = None

class Solution:
    def minValue(self, root):
        if root is None:
            return -1
        current = root
        while current.left is not None:
            current = current.left
        return current.data
