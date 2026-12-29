class Solution:
    def matrixBlockSum(self,mat,k):
        m,n=len(mat),len(mat[0])
        p=[[0]*(n+1) for _ in range(m+1)]
        for i,row in enumerate(mat,1):
            for j,x in enumerate(row,1):
                p[i][j]=p[i-1][j]+p[i][j-1]-p[i-1][j-1]+x
        for i in range(m):
            a,b=max(0,i-k),min(m,i+k+1)
            for j in range(n):
                c,d=max(0,j-k),min(n,j+k+1)
                mat[i][j]=p[b][d]-p[a][d]-p[b][c]+p[a][c]
        return mat
