class Solution:
    def middleSwap(self, mat):
        mat[1], mat[2] = mat[2], mat[1]
        for row in mat:
            row[1], row[2] = row[2], row[1]
