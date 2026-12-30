class Solution:
    def maximumValue(self, n, s, m):
        if n == 1:
            return s
        return s+1+(n//2)*(m-1)
