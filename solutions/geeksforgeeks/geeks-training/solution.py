class Solution:
    def maximumPoints(self, mat):
        a = b = c = 0
        for x,y,z in mat:
            a,b,c = x+max(b,c),y+max(a,c),z+max(a,b)
        return max(a,b,c)
