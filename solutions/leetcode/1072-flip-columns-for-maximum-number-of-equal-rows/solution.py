class Solution:
    def maxEqualRowsAfterFlips(self,matrix):
        from collections import Counter
        counts=Counter(tuple(x^row[0] for x in row) for row in matrix)
        return max(counts.values())
