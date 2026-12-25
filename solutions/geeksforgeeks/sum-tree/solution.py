class Node:
    def __init__(self, val):
        self.data = val
        self.right = None
        self.left = None

class Solution:
    def isSumTree(self, node):
        def check(node):
            if not node:
                return True, 0
            if not node.left and not node.right:
                return True, node.data

            left_is_sum, left_sum = check(node.left)
            right_is_sum, right_sum = check(node.right)

            if left_is_sum and right_is_sum and node.data == left_sum + right_sum:
                return True, node.data + left_sum + right_sum

            return False, 0

        is_sum, _ = check(node)
        return is_sum
