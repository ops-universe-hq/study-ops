class Solution:
    def widthOfBinaryTree(self,root):
        level=[(root,0)]
        best=0
        while level:
            first=level[0][1]
            best=max(best,level[-1][1]-first+1)
            nxt=[]
            for node,i in level:
                j=2*(i-first)
                if node.left: nxt.append((node.left,j))
                if node.right: nxt.append((node.right,j+1))
            level=nxt
        return best
