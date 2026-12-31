class Solution:
    def linkMatrix(self,mat):
        prev=None
        for row in reversed(mat):
            cur=[Node(x) for x in row]
            for i,node in enumerate(cur):
                if i+1<len(cur): node.right=cur[i+1]
                if prev: node.down=prev[i]
            prev=cur
        return prev[0] if prev else None
