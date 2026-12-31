class Solution:
    def sumTriangles(self, mat):
        return [sum(sum(r[i:]) for i,r in enumerate(mat)),sum(sum(r[:i+1]) for i,r in enumerate(mat))]
