class Solution:
    def maxLevelSum(self,root):
        level=[root]
        best=-float('inf')
        depth=0
        while level:
            depth+=1
            s=sum(x.val for x in level)
            if s>best: best,ans=s,depth
            level=[y for x in level for y in (x.left,x.right) if y]
        return ans
