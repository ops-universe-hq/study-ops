class Solution:
    def booleanMatrix(self, mat):
        rows = list(map(any,mat))
        cols = list(map(any,zip(*mat)))
        for i,row in enumerate(mat):
            for j in range(len(row)):
                row[j] = int(rows[i] or cols[j])
