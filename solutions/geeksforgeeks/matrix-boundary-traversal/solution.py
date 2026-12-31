class Solution:
    def boundaryTraversal(self, mat):
        if len(mat)==1:
            return mat[0]
        if len(mat[0])==1:
            return [r[0] for r in mat]
        return mat[0]+[r[-1] for r in mat[1:-1]]+mat[-1][::-1]+[r[0] for r in mat[-2:0:-1]]
