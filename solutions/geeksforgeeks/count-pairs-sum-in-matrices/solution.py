class Solution:
    def countPairs(self, mat1, mat2, x):
        values = {v for row in mat2 for v in row}
        return sum(x-v in values for row in mat1 for v in row)
