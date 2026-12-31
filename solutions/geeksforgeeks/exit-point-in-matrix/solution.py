class Solution:
    def exitPoint(self, mat):
        i = j = di = 0
        dj = 1
        while 0<=i<len(mat) and 0<=j<len(mat[0]):
            if mat[i][j]:
                mat[i][j] = 0
                di,dj = dj,-di
            i += di
            j += dj
        return [i-di,j-dj]
