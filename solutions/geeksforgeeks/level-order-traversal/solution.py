class Node:
    def __init__(self, val):
        self.data = val
        self.left = None
        self.right = None

class Solution:
    def levelOrder(self, root):
        if not root:
            return []

        result = []
        queue = [root]

        while queue:
            current_node = queue.pop(0)
            result.append(current_node.data)

            if current_node.left:
                queue.append(current_node.left)
            if current_node.right:
                queue.append(current_node.right)

        return result
