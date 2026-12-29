class Solution:
    def minSensors(self, n, m, k):
        width = 2*k+1
        return ((n+width-1)//width)*((m+width-1)//width)
