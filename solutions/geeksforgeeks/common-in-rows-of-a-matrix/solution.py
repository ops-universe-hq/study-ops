class Solution:
    def distinct(self, mat):
        common = set(mat[0])
        for row in mat[1:]:
            common.intersection_update(row)
        return len(common)
