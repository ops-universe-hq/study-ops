class Solution:
    def isCompleteTree(self, root: TreeNode | None) -> bool:
        if not root:
            return True

        queue = [root]
        end = False

        while queue:
            node = queue.pop(0)

            if not node:
                end = True
            else:
                if end:
                    return False
                queue.append(node.left)
                queue.append(node.right)

        return True
