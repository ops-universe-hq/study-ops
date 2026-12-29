class Solution:
    def treePathsSum(self, root):
        stack = [(root, 0)]
        total = 0
        while stack:
            node, n = stack.pop()
            if not node:
                continue
            n = n * 10 + node.data
            if not node.left and not node.right:
                total += n
            else:
                stack.extend([(node.left, n), (node.right, n)])
        return total
