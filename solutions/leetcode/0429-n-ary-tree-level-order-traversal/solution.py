class Solution:
    def levelOrder(self,root):
        level=[root] if root else []
        out=[]
        while level:
            out.append([node.val for node in level])
            level=[v for node in level for v in node.children]
        return out
