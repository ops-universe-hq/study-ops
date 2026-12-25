class Solution:
    def buildTree(self,preorder,inorder):
        pos={x:i for i,x in enumerate(inorder)}
        items=iter(preorder)
        def build(l,r):
            if l>=r: return None
            x=next(items)
            m=pos[x]
            return TreeNode(x,build(l,m),build(m+1,r))
        return build(0,len(inorder))
