class Solution:
    def countDominantNodes(self, root):
        count = 0
        def visit(node):
            nonlocal count
            if not node:
                return 0
            largest = max(node.val,visit(node.left),visit(node.right))
            count += node.val == largest
            return largest
        visit(root)
        return count
