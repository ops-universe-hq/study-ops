class Solution:
    def sortedMatrix(self, mat):
        n = len(mat)
        flat = []
        for i in range(n):
            for j in range(n):
                flat.append(mat[i][j])
        flat.sort()
        idx = 0
        for i in range(n):
            for j in range(n):
                mat[i][j] = flat[idx]
                idx += 1
        return mat
