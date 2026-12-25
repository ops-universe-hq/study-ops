class Node:
    def __init__(self, val):
        self.right = None
        self.data = val
        self.left = None

class Solution:
    def findTarget(self, root: 'Node', target: int) -> bool:
        seen = set()

        def inorder(node):
            if not node:
                return False
            if inorder(node.left):
                return True
            if target - node.data in seen:
                return True
            seen.add(node.data)
            return inorder(node.right)

        return inorder(root)
