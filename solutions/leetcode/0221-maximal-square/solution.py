class Solution:
    def maximalSquare(self, matrix):
        dp=[0]*(len(matrix[0])+1)
        best=0
        for row in matrix:
            diag=0
            for j,x in enumerate(row,1):
                old=dp[j]
                dp[j]=1+min(diag,old,dp[j-1]) if x=='1' else 0
                best=max(best,dp[j])
                diag=old
        return best*best
