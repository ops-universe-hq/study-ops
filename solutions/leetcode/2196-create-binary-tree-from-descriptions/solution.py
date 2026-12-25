class Solution:
    def createBinaryTree(self, descriptions):
        nodes={}
        children=set()
        for a,b,left in descriptions:
            parent=nodes.setdefault(a,TreeNode(a))
            child=nodes.setdefault(b,TreeNode(b))
            children.add(b)
            if left: parent.left=child
            else: parent.right=child
        return nodes[(nodes.keys()-children).pop()]
