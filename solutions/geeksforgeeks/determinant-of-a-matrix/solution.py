class Solution:
    def determinantMat(self, mat):
        n = len(mat)
        sign = prev = 1
        for k in range(n-1):
            r = next((i for i in range(k,n) if mat[i][k]),None)
            if r is None:
                return 0
            if r!=k:
                mat[r],mat[k] = mat[k],mat[r]
                sign = -sign
            p = mat[k][k]
            for i in range(k+1,n):
                for j in range(k+1,n):
                    mat[i][j] = (mat[i][j]*p-mat[i][k]*mat[k][j])//prev
            prev = p
        return sign*mat[-1][-1]
