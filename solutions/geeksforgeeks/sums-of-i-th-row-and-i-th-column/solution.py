class Solution:
    def sumOfRowCol(self, mat):
        return all(sum(row)==sum(col) for row,col in zip(mat,zip(*mat)))
