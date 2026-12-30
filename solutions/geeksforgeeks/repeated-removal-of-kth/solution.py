class Solution:
    def getCandidate(self, n, k):
        x = 1
        while k > 1 and x*k <= n:
            x *= k
        return x
