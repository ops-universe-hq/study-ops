class Solution:
    def maxSideLength(self,mat,threshold):
        m,n=len(mat),len(mat[0])
        p=[[0]*(n+1) for _ in range(m+1)]
        best=0
        for i,row in enumerate(mat,1):
            for j,x in enumerate(row,1):
                p[i][j]=p[i-1][j]+p[i][j-1]-p[i-1][j-1]+x
                k=best+1
                if min(i,j)>=k:
                    total=p[i][j]-p[i-k][j]-p[i][j-k]+p[i-k][j-k]
                    if total<=threshold: best=k
        return best
