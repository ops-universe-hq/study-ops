class Solution:
    def lcaDeepestLeaves(self,root):
        def f(t):
            if not t: return 0,None
            a,x=f(t.left)
            b,y=f(t.right)
            if a>b: return a+1,x
            if b>a: return b+1,y
            return a+1,t
        return f(root)[1]
