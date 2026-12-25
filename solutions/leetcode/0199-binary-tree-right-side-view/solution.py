class Solution:
    def rightSideView(self,root):
        level=[root] if root else []
        ans=[]
        while level:
            ans.append(level[-1].val)
            level=[y for x in level for y in (x.left,x.right) if y]
        return ans
