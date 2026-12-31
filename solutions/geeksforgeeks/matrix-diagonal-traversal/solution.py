class Solution:
    def diagView(self, mat):
        n = len(mat)
        return [mat[i][d-i] for d in range(2*n-1) for i in range(max(0,d-n+1),min(n,d+1))]
