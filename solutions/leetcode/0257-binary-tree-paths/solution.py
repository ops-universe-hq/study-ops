class Solution:
    def binaryTreePaths(self, root):
        result = []
        def visit(node, prefix):
            if node:
                path = prefix + str(node.val)
                if not node.left and not node.right:
                    result.append(path)
                else:
                    visit(node.left, path+'->')
                    visit(node.right, path+'->')
        visit(root,'')
        return result
