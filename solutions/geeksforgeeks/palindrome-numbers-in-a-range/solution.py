class Solution:
    def printPalindromes(self, m, n):
        return [i for i in range(m,n+1) if str(i)==str(i)[::-1]]
