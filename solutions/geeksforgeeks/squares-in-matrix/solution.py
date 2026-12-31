class Solution:
    def squaresInMatrix(self, m, n):
        k = min(m,n)
        return k*(k+1)*(3*max(m,n)-k+1)//6
