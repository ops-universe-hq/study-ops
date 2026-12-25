class Solution:
    def printTree(self,root):
        def height(t):
            return 1+max(height(t.left),height(t.right)) if t else 0
        h=height(root)
        n=(1<<h)-1
        out=[['']*n for _ in range(h)]
        def fill(t,i,l,r):
            if not t: return
            m=(l+r)//2
            out[i][m]=str(t.val)
            fill(t.left,i+1,l,m)
            fill(t.right,i+1,m+1,r)
        fill(root,0,0,n)
        return out
