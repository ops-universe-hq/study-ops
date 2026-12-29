class Solution:
    def flattenBST(self, root):
        head = prev = None
        stack = []
        while root or stack:
            while root:
                stack.append(root)
                root = root.left
            root = stack.pop()
            root.left = None
            if prev: prev.right = root
            else: head = root
            prev = root
            root = root.right
        return head
