class Solution:
    def insertIntoBST(self, root, val):
        if not root: return TreeNode(val)
        u=root
        while True:
            if val<u.val:
                if not u.left:
                    u.left=TreeNode(val)
                    break
                u=u.left
            else:
                if not u.right:
                    u.right=TreeNode(val)
                    break
                u=u.right
        return root
