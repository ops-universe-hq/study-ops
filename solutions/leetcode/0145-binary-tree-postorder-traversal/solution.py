class Solution:
    def postorderTraversal(self, root):
        out = []
        stack = [root]
        while stack:
            node = stack.pop()
            if node:
                out.append(node.val)
                stack.extend((node.left,node.right))
        return out[::-1]
