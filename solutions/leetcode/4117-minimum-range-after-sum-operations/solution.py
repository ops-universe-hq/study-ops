class Solution:
    def minRange(self, a, b, c):
        low,mid,high = sorted((a,b,c))
        return min(high-low,mid)
