class Solution:
    def rotateMatrix(self, mat):
        n,m = len(mat),len(mat[0])
        for i in range(min(n,m)//2):
            b,r = n-1-i,m-1-i
            prev = mat[i+1][i]
            for j in range(i,r):
                prev,mat[i][j] = mat[i][j],prev
            for j in range(i,b):
                prev,mat[j][r] = mat[j][r],prev
            for j in range(r,i,-1):
                prev,mat[b][j] = mat[b][j],prev
            for j in range(b,i,-1):
                prev,mat[j][i] = mat[j][i],prev
        return mat
