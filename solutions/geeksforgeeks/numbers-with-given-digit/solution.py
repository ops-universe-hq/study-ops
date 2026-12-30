class Solution:
    def findNumbers(self, n, d):
        return [i for i in range(n+1) if str(d) in str(i)]
