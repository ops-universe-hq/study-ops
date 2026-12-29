class Solution:
    def deepestLeavesSum(self,root):
        level=[root]
        while level:
            ans=sum(x.val for x in level)
            level=[y for x in level for y in (x.left,x.right) if y]
        return ans
