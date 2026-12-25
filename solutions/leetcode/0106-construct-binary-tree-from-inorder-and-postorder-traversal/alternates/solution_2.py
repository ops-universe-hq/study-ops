class Solution:
    def buildTree(self, inorder: list[int], postorder: list[int]) -> TreeNode | None:
        positions = {value: i for i, value in enumerate(inorder)}
        def build(lo, hi):
            if lo > hi: return None
            value = postorder.pop()
            root = TreeNode(value)
            mid = positions[value]
            root.right = build(mid + 1, hi)
            root.left = build(lo, mid - 1)
            return root
        return build(0, len(inorder) - 1)
