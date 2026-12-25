from collections import defaultdict

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def findDuplicateSubtrees(self, root: TreeNode | None) -> list[TreeNode | None]:
        trees = defaultdict(list)

        def traverse(node):
            if not node:
                return "#"

            left_id = traverse(node.left)
            right_id = traverse(node.right)

            sub_tree = f"{node.val},{left_id},{right_id}"
            trees[sub_tree].append(node)
            return sub_tree

        traverse(root)

        return [nodes[0] for nodes in trees.values() if len(nodes) > 1]
