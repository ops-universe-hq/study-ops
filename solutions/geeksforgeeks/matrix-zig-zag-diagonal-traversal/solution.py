class Solution:
    def matrixDiagonally(self, mat):
        n = len(mat)
        out = []
        for d in range(2*n-1):
            row = [mat[i][d-i] for i in range(max(0,d-n+1),min(n,d+1))]
            out.extend(row if d%2 else reversed(row))
        return out
