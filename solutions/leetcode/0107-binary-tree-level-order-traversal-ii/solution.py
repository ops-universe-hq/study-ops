class Solution:
    def levelOrderBottom(self,root):
        level=[root] if root else []
        out=[]
        while level:
            out.append([x.val for x in level])
            level=[y for x in level for y in (x.left,x.right) if y]
        return out[::-1]
