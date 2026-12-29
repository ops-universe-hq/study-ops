class Solution:
    def kthCommonAncestor(self, root, k, x, y):
        path = []
        x,y = sorted((x,y))
        while root:
            path.append(root.data)
            if x<=root.data<=y:
                break
            root = root.left if root.data>y else root.right
        return path[-k] if len(path)>=k else -1
