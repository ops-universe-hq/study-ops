class Solution:
    def reverseSpiral(self, mat):
        a,b,c,d = 0,len(mat)-1,0,len(mat[0])-1
        out = []
        while a<=b and c<=d:
            out.extend(mat[a][c:d+1])
            out.extend(mat[i][d] for i in range(a+1,b+1))
            if a<b and c<d:
                out.extend(mat[b][c:d][::-1])
                out.extend(mat[i][c] for i in range(b-1,a,-1))
            a,b,c,d = a+1,b-1,c+1,d-1
        return out[::-1]
