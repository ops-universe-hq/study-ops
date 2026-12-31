class Solution:
    def rotateMatrix(self, k, mat):
        k %= len(mat[0])
        return [row[k:]+row[:k] for row in mat]
