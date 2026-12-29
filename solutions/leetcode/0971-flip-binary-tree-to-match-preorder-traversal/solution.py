class Solution:
    def flipMatchVoyage(self,root,voyage):
        stack=[root]
        out=[]
        i=0
        while stack:
            node=stack.pop()
            if not node: continue
            if node.val!=voyage[i]: return [-1]
            i+=1
            if node.left and node.left.val!=voyage[i]:
                out.append(node.val)
                stack.extend([node.left,node.right])
            else: stack.extend([node.right,node.left])
        return out
