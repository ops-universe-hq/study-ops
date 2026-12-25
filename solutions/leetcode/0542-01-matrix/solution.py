class Solution:
    def updateMatrix(self,mat):
        from collections import deque
        m,n=len(mat),len(mat[0])
        q=deque()
        for i,row in enumerate(mat):
            for j,x in enumerate(row):
                if x: row[j]=-1
                else: q.append((i,j))
        while q:
            i,j=q.popleft()
            for a,b in ((i-1,j),(i+1,j),(i,j-1),(i,j+1)):
                if 0<=a<m and 0<=b<n and mat[a][b]==-1:
                    mat[a][b]=mat[i][j]+1
                    q.append((a,b))
        return mat
