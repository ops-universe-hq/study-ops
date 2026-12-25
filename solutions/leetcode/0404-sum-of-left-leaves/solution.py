class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def sumOfLeftLeaves(self, root: TreeNode | None) -> int:
        if not root:
            return 0

        sum_val = 0

        if root.left:
            if not root.left.left and not root.left.right:
                sum_val += root.left.val
            else:
                sum_val += self.sumOfLeftLeaves(root.left)

        if root.right:
            sum_val += self.sumOfLeftLeaves(root.right)

        return sum_val
