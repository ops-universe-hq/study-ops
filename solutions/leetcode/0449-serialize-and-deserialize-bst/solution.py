class Codec:
    def serialize(self,root):
        out=[]
        def visit(n):
            if not n: return
            out.append(str(n.val))
            visit(n.left)
            visit(n.right)
        visit(root)
        return ' '.join(out)
    def deserialize(self,data):
        a=list(map(int,data.split()))[::-1]
        def build(lo,hi):
            if not a or not lo<a[-1]<hi: return None
            v=a.pop()
            return TreeNode(v,build(lo,v),build(v,hi))
        return build(float('-inf'),float('inf'))
