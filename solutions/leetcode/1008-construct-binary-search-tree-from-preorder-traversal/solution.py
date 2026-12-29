class Solution:
    def bstFromPreorder(self,preorder):
        i=0
        def build(limit):
            nonlocal i
            if i==len(preorder) or preorder[i]>limit: return None
            x=preorder[i]
            i+=1
            return TreeNode(x,build(x),build(limit))
        return build(float('inf'))
