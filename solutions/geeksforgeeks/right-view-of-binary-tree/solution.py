class Solution:
    def rightView(self,root):
        level=[root] if root else []
        out=[]
        while level:
            out.append(level[-1].data)
            level=[y for x in level for y in (x.left,x.right) if y]
        return out
