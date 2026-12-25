class Solution:
    def intersect(self,quadTree1,quadTree2):
        a,b=quadTree1,quadTree2
        if a.isLeaf: return a if a.val else b
        if b.isLeaf: return b if b.val else a
        names=['topLeft','topRight','bottomLeft','bottomRight']
        c=[self.intersect(getattr(a,k),getattr(b,k)) for k in names]
        if all(x.isLeaf and x.val==c[0].val for x in c): return c[0]
        return Node(False,False,*c)
