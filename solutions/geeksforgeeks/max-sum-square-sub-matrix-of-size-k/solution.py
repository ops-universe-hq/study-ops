class Solution:
    def maximumSum(self, mat, k):
        n = len(mat)
        cols = [0]*n
        best = -float('inf')
        for i,row in enumerate(mat):
            total = 0
            for j,x in enumerate(row):
                cols[j] += x
                if i>=k:
                    cols[j] -= mat[i-k][j]
                total += cols[j]
                if j>=k:
                    total -= cols[j-k]
                if i>=k-1 and j>=k-1:
                    best = max(best,total)
        return best
