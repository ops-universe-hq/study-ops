class Solution:
    def connect(self,root):
        level=[root] if root else []
        while level:
            for a,b in zip(level,level[1:]): a.next=b
            level=[y for x in level for y in (x.left,x.right) if y]
        return root
