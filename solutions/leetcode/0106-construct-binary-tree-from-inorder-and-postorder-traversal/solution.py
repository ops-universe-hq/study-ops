class Solution:
    def buildTree(self, inorder, postorder):
        idx = {x:i for i,x in enumerate(inorder)}
        def make(l,r):
            if l>=r: return None
            v = postorder.pop()
            node = TreeNode(v)
            node.right = make(idx[v]+1,r)
            node.left = make(l,idx[v])
            return node
        return make(0,len(inorder))
