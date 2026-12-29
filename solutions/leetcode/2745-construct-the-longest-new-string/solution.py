class Solution:
    def longestString(self, x, y, z):
        return 2*(2*min(x,y)+(x!=y)+z)
