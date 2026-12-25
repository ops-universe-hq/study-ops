class Solution:
    def repeatedRows(self, mat):
        seen = set()
        result = []
        for i, row in enumerate(mat):
            t_row = tuple(row)
            if t_row in seen:
                result.append(i)
            else:
                seen.add(t_row)
        return result
