class Solution:
    def minRow(self, mat):
        return 1+min(range(len(mat)),key=lambda i:sum(mat[i]))
