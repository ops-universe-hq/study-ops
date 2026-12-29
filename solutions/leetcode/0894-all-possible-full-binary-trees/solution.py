class Solution:
    def allPossibleFBT(self,n):
        from functools import cache
        @cache
        def build(k):
            if k==1: return [TreeNode(0)]
            out=[]
            for i in range(1,k-1,2):
                for l in build(i):
                    for r in build(k-1-i):
                        out.append(TreeNode(0,l,r))
            return out
        return build(n)
