class Solution:
    def getAllElements(self, root1: Optional[TreeNode], root2: Optional[TreeNode]) -> list[int]:
        def walk(root):
            if root:
                yield from walk(root.left)
                yield root.val
                yield from walk(root.right)
        return sorted(list(walk(root1))+list(walk(root2)))
