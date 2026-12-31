class Solution:
    def maxHourglass(self, mat):
        return max((sum(mat[i][j:j+3])+mat[i+1][j+1]+sum(mat[i+2][j:j+3]) for i in range(len(mat)-2) for j in range(len(mat[0])-2)),default=-1)
