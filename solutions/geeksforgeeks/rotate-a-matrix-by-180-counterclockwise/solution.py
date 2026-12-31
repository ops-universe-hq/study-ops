class Solution:
    def rotateMatrix(self, mat):
        mat.reverse()
        for row in mat:
            row.reverse()
